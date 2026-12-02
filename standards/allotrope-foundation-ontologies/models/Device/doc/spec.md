<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Device
==============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A device is an artifact that is designed to perform a function primarily by means of its mechanical or electrical nature. [Allotrope] (AFO REC/2026/09 class 'device', http://purl.allotrope.org/ontologies/equipment#AFE_0000354. The entity type is the PascalCase form of the AFO skos:prefLabel; attribute names are the camelCase form of the prefLabels of the AFO relations and facet classes they stand for.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Device'
- `name[string]`: The name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `afoClass[array]`: Not an AFO term (Smart Data Models addition): the AFO classes this entity is an instance of, given by their skos:prefLabel, verbatim. Stands for rdf:type; covers the 132 classes of the AFO REC/2026/09 'device' branch (the root class and all its subclasses, including classes defined by owl:equivalentClass).
- `deviceIdentifier[string]`: AFO class 'device identifier': A device identifier is an identifier that identifies some device. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0002018](http://purl.allotrope.org/ontologies/result#AFR_0002018)
- `equipmentSerialNumber[string]`: AFO class 'equipment serial number': Equipment serial number is a serial number that identifies an equipment used in the measuring by its serial number. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0001119](http://purl.allotrope.org/ontologies/result#AFR_0001119)
- `modelNumber[string]`: AFO class 'model number': A model number is an information content entity specifically borne by catalogs, design specifications, advertising materials, inventory systems and similar that is about manufactured objects of the same class. The model number is an alternative term for the class. [IAO] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.obolibrary.org/obo/IAO_0000017](http://purl.obolibrary.org/obo/IAO_0000017)
- `productManufacturer[string]`: AFO class 'product manufacturer': A product manufacturer is a symbol that denotes the organizational entity manufacturing some entity with a product role (economic). [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0001258](http://purl.allotrope.org/ontologies/result#AFR_0001258)
- `firmwareVersion[string]`: AFO class 'firmware version': A firmware version is a version number that identifies the firmware of a device. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0001259](http://purl.allotrope.org/ontologies/result#AFR_0001259)
- `hasComponent[array]`: AFO 'has component': A physical object that forms a system that has as part a physical entity that is one of its components. [Allotrope] Points to Device entities that are components of this device (detector, pump, autosampler, column...). Model: [http://purl.allotrope.org/ontologies/property#AFX_0000972](http://purl.allotrope.org/ontologies/property#AFX_0000972)
- `componentOf[uri]`: AFO 'component of': A physical object that is a component that is a physical part of another physical object that is a system. [Allotrope] Points to the Device entity (system) this device is a component of. Model: [http://purl.allotrope.org/ontologies/property#AFX_0000939](http://purl.allotrope.org/ontologies/property#AFX_0000939)
- `contains[array]`: AFO 'contains': The relation between a container and its physical content. A material entity a contains a material entity b if b is located in some cavity of a. [Allotrope] Points to PortionOfMaterial entities held by this device when it is a container. Model: [http://purl.allotrope.org/ontologies/property#AFX_0001048](http://purl.allotrope.org/ontologies/property#AFX_0001048)
- `participatesIn[array]`: AFO 'participates in': A relation between a continuant and a process, in which the continuant is somehow involved in the process [RO] Points to PlannedProcess entities in which the device takes part. Model: [http://purl.obolibrary.org/obo/RO_0000056](http://purl.obolibrary.org/obo/RO_0000056)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `afoClass`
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
Device:
  properties:
    id:
      type: string
      format: uri
      description: Unique identifier of the entity.
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Device
      description: NGSI-LD Entity type. It must be equal to 'Device'
      x-ngsi:
        type: Property
    name:
      type: string
      description: The name of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/name
    description:
      type: string
      description: A description of this item.
      x-ngsi:
        type: Property
        model: https://schema.org/description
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
    afoClass:
      type: array
      minItems: 1
      uniqueItems: true
      items:
        type: string
        enum:
        - agitator
        - aperture
        - autosampler
        - balance
        - barcode reader
        - basket
        - bath
        - beamsplitter
        - bench
        - calorimeter
        - capillary
        - channel (communication)
        - chromatograph
        - chromatography column
        - clock
        - collecting device
        - communication device
        - compression device
        - computer
        - condenser lens
        - connecting device
        - container
        - controlled lab reactor
        - controller
        - conversion device
        - cooling device
        - coulometer
        - coupling device
        - covering device
        - damper
        - data acquisition device
        - degasser
        - detector
        - device
        - diode
        - disconnecting device
        - disintegration device
        - display
        - dissolution vessel
        - distribution device
        - divergence slit
        - electrochemical coulometer
        - electrode
        - electrolytic conductivity detector
        - electromagnetic radiation source
        - electron capture detector
        - electronic absorbance detector
        - evaporative light scattering detector
        - flame ionization detector
        - flame photometric detector
        - fluorescence detector
        - force gauge
        - fraction collector
        - frequency synthesizer
        - gas chromatograph
        - gripping device
        - guard slit
        - guiding device
        - heater bar
        - heating device
        - homogenizer
        - inhibition device
        - injection device
        - input device
        - ion detector
        - ion source
        - jacket
        - jar
        - lamp
        - lens
        - liquid chromatograph
        - mass flow controller
        - mass spectrometer
        - mass-to-charge analyzer
        - measurement component
        - measurement device
        - microscope
        - mixer
        - multimeter
        - nitrogen chemiluminescence detector
        - nitrogen-phosphorus detector
        - nozzle
        - observation device
        - optical device
        - optical microscope
        - oven
        - pan
        - photometer
        - placement device
        - plate heater
        - pressure sensor
        - probe
        - pump
        - radiation source
        - Raman spectrometer
        - reactor
        - receiving slit
        - refractive index detector
        - reservoir
        - sample measurement interface
        - sampler
        - sensor
        - separation column
        - separation device
        - server
        - shaping device
        - slit
        - Soller slit
        - solvent channel
        - spectrometer
        - spectrophotometer
        - splitter
        - stirrer
        - sulfur chemiluminescence detector
        - supercritical-fluid chromatograph
        - syringe
        - table
        - temperature controller
        - thermal conductivity detector
        - thermometer
        - titrator
        - transferring device
        - tray
        - tube
        - tubing connector
        - valve
        - vial
        - vial container
        - vial rack
        - visible lamp
        - weighing device
        - well plate
      description: 'Not an AFO term (Smart Data Models addition): the AFO classes this entity is an instance of, given by their skos:prefLabel, verbatim. Stands for rdf:type; covers the 132 classes of the AFO REC/2026/09 ''device'' branch (the root class and all its subclasses, including classes defined by owl:equivalentClass).'
      x-ngsi:
        type: Property
    deviceIdentifier:
      type: string
      description: 'AFO class ''device identifier'': A device identifier is an identifier that identifies some device. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0002018
    equipmentSerialNumber:
      type: string
      description: 'AFO class ''equipment serial number'': Equipment serial number is a serial number that identifies an equipment used in the measuring by its serial number. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0001119
    modelNumber:
      type: string
      description: 'AFO class ''model number'': A model number is an information content entity specifically borne by catalogs, design specifications, advertising materials, inventory systems and similar that is about manufactured objects of the same class. The model number is an alternative term for the class. [IAO] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.obolibrary.org/obo/IAO_0000017
    productManufacturer:
      type: string
      description: 'AFO class ''product manufacturer'': A product manufacturer is a symbol that denotes the organizational entity manufacturing some entity with a product role (economic). [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0001258
    firmwareVersion:
      type: string
      description: 'AFO class ''firmware version'': A firmware version is a version number that identifies the firmware of a device. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0001259
    hasComponent:
      type: array
      items:
        type: string
        format: uri
      description: 'AFO ''has component'': A physical object that forms a system that has as part a physical entity that is one of its components. [Allotrope] Points to Device entities that are components of this device (detector, pump, autosampler, column...).'
      x-ngsi:
        type: Relationship
        model: http://purl.allotrope.org/ontologies/property#AFX_0000972
    componentOf:
      type: string
      format: uri
      description: 'AFO ''component of'': A physical object that is a component that is a physical part of another physical object that is a system. [Allotrope] Points to the Device entity (system) this device is a component of.'
      x-ngsi:
        type: Relationship
        model: http://purl.allotrope.org/ontologies/property#AFX_0000939
    contains:
      type: array
      items:
        type: string
        format: uri
      description: 'AFO ''contains'': The relation between a container and its physical content. A material entity a contains a material entity b if b is located in some cavity of a. [Allotrope] Points to PortionOfMaterial entities held by this device when it is a container.'
      x-ngsi:
        type: Relationship
        model: http://purl.allotrope.org/ontologies/property#AFX_0001048
    participatesIn:
      type: array
      items:
        type: string
        format: uri
      description: 'AFO ''participates in'': A relation between a continuant and a process, in which the continuant is somehow involved in the process [RO] Points to PlannedProcess entities in which the device takes part.'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/RO_0000056
  type: object
  description: A device is an artifact that is designed to perform a function primarily by means of its mechanical or electrical nature. [Allotrope] (AFO REC/2026/09 class 'device', http://purl.allotrope.org/ontologies/equipment#AFE_0000354. The entity type is the PascalCase form of the AFO skos:prefLabel; attribute names are the camelCase form of the prefLabels of the AFO relations and facet classes they stand for.)
  required:
  - id
  - type
  - afoClass
  x-version: 0.0.1
  x-model-tags: AFO,Allotrope,Laboratory,Instrument,Equipment
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/Device/schema.json
  x-license-url: https://spdx.org/licenses/CC-BY-4.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Device NGSI-v2 key-values Example

Here is an example of a Device in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:lc-qc-03",
  "type": "Device",
  "name": "HPLC system QC-03",
  "description": "Liquid chromatograph with autosampler and UV detector, quality control laboratory.",
  "afoClass": [
    "liquid chromatograph"
  ],
  "deviceIdentifier": "LC-QC-03",
  "equipmentSerialNumber": "EX-0000-1234",
  "modelNumber": "EXAMPLE-LC-100",
  "productManufacturer": "Example Instruments (fictitious)",
  "firmwareVersion": "2.4.1",
  "hasComponent": [
    "urn:ngsi-ld:Device:lc-qc-03-uv-detector",
    "urn:ngsi-ld:Device:lc-qc-03-autosampler"
  ],
  "participatesIn": [
    "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01"
  ],
  "source": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/"
}
```

</details>

#### Device NGSI-v2 normalized Example

Here is an example of a Device in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:lc-qc-03",
  "type": "Device",
  "name": {
    "type": "Text",
    "value": "HPLC system QC-03"
  },
  "description": {
    "type": "Text",
    "value": "Liquid chromatograph with autosampler and UV detector, quality control laboratory."
  },
  "afoClass": {
    "type": "StructuredValue",
    "value": [
      "liquid chromatograph"
    ]
  },
  "deviceIdentifier": {
    "type": "Text",
    "value": "LC-QC-03"
  },
  "equipmentSerialNumber": {
    "type": "Text",
    "value": "EX-0000-1234"
  },
  "modelNumber": {
    "type": "Text",
    "value": "EXAMPLE-LC-100"
  },
  "productManufacturer": {
    "type": "Text",
    "value": "Example Instruments (fictitious)"
  },
  "firmwareVersion": {
    "type": "Text",
    "value": "2.4.1"
  },
  "hasComponent": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Device:lc-qc-03-uv-detector",
      "urn:ngsi-ld:Device:lc-qc-03-autosampler"
    ]
  },
  "participatesIn": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/"
  }
}
```

</details>

#### Device NGSI-LD key-values Example

Here is an example of a Device in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:lc-qc-03",
  "type": "Device",
  "name": "HPLC system QC-03",
  "description": "Liquid chromatograph with autosampler and UV detector, quality control laboratory.",
  "afoClass": [
    "liquid chromatograph"
  ],
  "deviceIdentifier": "LC-QC-03",
  "equipmentSerialNumber": "EX-0000-1234",
  "modelNumber": "EXAMPLE-LC-100",
  "productManufacturer": "Example Instruments (fictitious)",
  "firmwareVersion": "2.4.1",
  "hasComponent": [
    "urn:ngsi-ld:Device:lc-qc-03-uv-detector",
    "urn:ngsi-ld:Device:lc-qc-03-autosampler"
  ],
  "participatesIn": [
    "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01"
  ],
  "source": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/Device/context.jsonld"
  ]
}
```

</details>

#### Device NGSI-LD normalized Example

Here is an example of a Device in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:lc-qc-03",
  "type": "Device",
  "name": {
    "type": "Property",
    "value": "HPLC system QC-03"
  },
  "description": {
    "type": "Property",
    "value": "Liquid chromatograph with autosampler and UV detector, quality control laboratory."
  },
  "afoClass": {
    "type": "Property",
    "value": [
      "liquid chromatograph"
    ]
  },
  "deviceIdentifier": {
    "type": "Property",
    "value": "LC-QC-03"
  },
  "equipmentSerialNumber": {
    "type": "Property",
    "value": "EX-0000-1234"
  },
  "modelNumber": {
    "type": "Property",
    "value": "EXAMPLE-LC-100"
  },
  "productManufacturer": {
    "type": "Property",
    "value": "Example Instruments (fictitious)"
  },
  "firmwareVersion": {
    "type": "Property",
    "value": "2.4.1"
  },
  "hasComponent": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Device:lc-qc-03-uv-detector",
      "urn:ngsi-ld:Device:lc-qc-03-autosampler"
    ]
  },
  "participatesIn": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/Device/context.jsonld"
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
