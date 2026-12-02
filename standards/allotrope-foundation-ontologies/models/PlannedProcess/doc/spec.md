<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PlannedProcess
======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A processual entity that realizes a plan which is the concretization of a plan specification. [IAO] (AFO REC/2026/09 class 'planned process', http://purl.obolibrary.org/obo/OBI_0000011. The entity type is the PascalCase form of the AFO skos:prefLabel; attribute names are the camelCase form of the prefLabels of the AFO relations and facet classes they stand for.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PlannedProcess'
- `name[string]`: The name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `afoClass[array]`: Not an AFO term (Smart Data Models addition): the AFO classes this entity is an instance of, given by their skos:prefLabel, verbatim. Stands for rdf:type; covers the 89 classes of the AFO REC/2026/09 'planned process' branch (the root class and all its subclasses, including classes defined by owl:equivalentClass).
- `measurementIdentifier[string]`: AFO class 'measurement identifier': Measurement id is measurement metadata that identifies the measuring run. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0001121](http://purl.allotrope.org/ontologies/result#AFR_0001121)
- `startTime[date-time]`: AFO class 'start time': A start time is a time that denotes the start of some process. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0002422](http://purl.allotrope.org/ontologies/result#AFR_0002422)
- `endTime[date-time]`: AFO class 'end time': An end time is a time that denotes the end of some process. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0002423](http://purl.allotrope.org/ontologies/result#AFR_0002423)
- `analyst[string]`: AFO class 'analyst': Analyst is measurement metadata about the name or identifier of a person that has the role of an analyst in the measurement. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Use a pseudonymous identifier, not a personal name. Model: [http://purl.allotrope.org/ontologies/result#AFR_0001116](http://purl.allotrope.org/ontologies/result#AFR_0001116)
- `hasMaterialInput[array]`: AFO 'has material input': Refers to the material entity that is an input of a process. [Allotrope] Points to PortionOfMaterial entities that enter the process (samples, standards, reagents). Model: [http://purl.allotrope.org/ontologies/property#AFX_0000696](http://purl.allotrope.org/ontologies/property#AFX_0000696)
- `hasMaterialOutput[array]`: AFO 'has material output': The material that is output of the process. [Allotrope] Points to PortionOfMaterial entities that come out of the process. Model: [http://purl.allotrope.org/ontologies/property#AFX_0000546](http://purl.allotrope.org/ontologies/property#AFX_0000546)
- `hasParticipant[array]`: AFO 'has participant': A relation between a process and a continuant, in which the continuant is somehow involved in the process [RO] Points to Device entities that take part in the process (instruments, components). Model: [http://purl.obolibrary.org/obo/RO_0000057](http://purl.obolibrary.org/obo/RO_0000057)
- `hasDataOutput[array]`: AFO 'has data output': Relates a process with an information object that participates in the process and exists the end of the process. [Allotrope] Points to AssayResult entities produced by the process. Model: [http://purl.allotrope.org/ontologies/property#AFX_0000544](http://purl.allotrope.org/ontologies/property#AFX_0000544)
- `hasPrescription[uri]`: AFO 'has prescription': Has prescription relates an entity to an information content entity that is its prescription. [Allotrope] Points to the AnalyticalMethod entity that prescribes the process. Model: [http://purl.allotrope.org/ontologies/property#AFX_0002880](http://purl.allotrope.org/ontologies/property#AFX_0002880)
- `processQuantifiedBy[array]`: AFO 'process quantified by': Relation of some process that is quantified by some quantity value which expresses its duration relative to other process or a temporal aggregation function on the quantification of a quality of some participant over this duration. [Allotrope] Flattened: in AFO the bearer is quantified by a quantity value (qudt:QuantityValue, typed with an AFO quantification facet class) that has a numeric value and a unit; here each item gives that class (quantity), numericValue, unit and optionally standardUncertainty. Typical uses: process parameters and settings such as flow rate, temperature, injected volume or detection wavelength. Model: [http://purl.allotrope.org/ontologies/property#AFX_0002686](http://purl.allotrope.org/ontologies/property#AFX_0002686)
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
PlannedProcess:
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
      - PlannedProcess
      description: NGSI-LD Entity type. It must be equal to 'PlannedProcess'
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
        - amperometry
        - area scanning
        - background measurement
        - calibration
        - calorimetry
        - capillary electrophoresis
        - charge transport measurement
        - chromatography
        - colorimetry
        - concentration measurement
        - conductometry
        - coulometry
        - degassing
        - densitometry
        - dielectric polarization measurement
        - dielectrometry
        - differential scanning calorimetry
        - dilatometry
        - disintegration test
        - electrolytic conductivity measurement
        - electron capture measurement
        - electronic absorbance measurement
        - electrophoresis
        - equilibration
        - evaporative light scattering detection
        - experiment
        - flame ionization measurement
        - flame photometric detection
        - fluorimetry
        - formulation process
        - gas chromatography
        - granulometry
        - gravimetry
        - hardness test
        - interferometry
        - liquid chromatography
        - liquid-liquid chromatography
        - liquid-solid chromatography
        - luminescence measurement
        - magnetometry
        - manufacturing
        - mass analysis
        - mass spectrometry
        - material processing
        - material test
        - measuring
        - nitrogen chemiluminescence detection
        - nitrogen-phosphorus detection
        - number density measurement
        - optical density measurement
        - osmometry
        - particle sizing
        - pH measurement
        - piece counting
        - planned process
        - polarimetry
        - polymerase chain reaction
        - porosimetry
        - pressure measurement
        - program
        - project
        - quantification
        - reflectometry
        - refractive index measurement
        - reporting
        - rheometry
        - sample preparation
        - scanning
        - scanning calorimetry
        - sequential analysis process
        - sieve analysis
        - sorption-desorption measurements
        - standard preparation
        - study
        - sulfur chemiluminescence detection
        - supercritical-fluid chromatography
        - synthesis
        - t-test
        - temperature measurement
        - tensiometry
        - test
        - thermal conductivity measurement
        - time measurement
        - velocimetry
        - viscometry
        - voltammetry
        - volumetry
        - weighing
        - zeta-potential measurement
      description: 'Not an AFO term (Smart Data Models addition): the AFO classes this entity is an instance of, given by their skos:prefLabel, verbatim. Stands for rdf:type; covers the 89 classes of the AFO REC/2026/09 ''planned process'' branch (the root class and all its subclasses, including classes defined by owl:equivalentClass).'
      x-ngsi:
        type: Property
    measurementIdentifier:
      type: string
      description: 'AFO class ''measurement identifier'': Measurement id is measurement metadata that identifies the measuring run. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0001121
    startTime:
      type: string
      description: 'AFO class ''start time'': A start time is a time that denotes the start of some process. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0002422
      format: date-time
    endTime:
      type: string
      description: 'AFO class ''end time'': An end time is a time that denotes the end of some process. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0002423
      format: date-time
    analyst:
      type: string
      description: 'AFO class ''analyst'': Analyst is measurement metadata about the name or identifier of a person that has the role of an analyst in the measurement. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Use a pseudonymous identifier, not a personal name.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0001116
    hasMaterialInput:
      type: array
      items:
        type: string
        format: uri
      description: 'AFO ''has material input'': Refers to the material entity that is an input of a process. [Allotrope] Points to PortionOfMaterial entities that enter the process (samples, standards, reagents).'
      x-ngsi:
        type: Relationship
        model: http://purl.allotrope.org/ontologies/property#AFX_0000696
    hasMaterialOutput:
      type: array
      items:
        type: string
        format: uri
      description: 'AFO ''has material output'': The material that is output of the process. [Allotrope] Points to PortionOfMaterial entities that come out of the process.'
      x-ngsi:
        type: Relationship
        model: http://purl.allotrope.org/ontologies/property#AFX_0000546
    hasParticipant:
      type: array
      items:
        type: string
        format: uri
      description: 'AFO ''has participant'': A relation between a process and a continuant, in which the continuant is somehow involved in the process [RO] Points to Device entities that take part in the process (instruments, components).'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/RO_0000057
    hasDataOutput:
      type: array
      items:
        type: string
        format: uri
      description: 'AFO ''has data output'': Relates a process with an information object that participates in the process and exists the end of the process. [Allotrope] Points to AssayResult entities produced by the process.'
      x-ngsi:
        type: Relationship
        model: http://purl.allotrope.org/ontologies/property#AFX_0000544
    hasPrescription:
      type: string
      format: uri
      description: 'AFO ''has prescription'': Has prescription relates an entity to an information content entity that is its prescription. [Allotrope] Points to the AnalyticalMethod entity that prescribes the process.'
      x-ngsi:
        type: Relationship
        model: http://purl.allotrope.org/ontologies/property#AFX_0002880
    processQuantifiedBy:
      type: array
      items:
        type: object
        properties:
          quantity:
            type: string
            enum:
            - abrasion cycle count
            - abrasion weight
            - absolute intensity
            - absolute water content
            - absorbance
            - ambient humidity
            - ambient pressure
            - ambient temperature
            - amount of substance
            - analyte molar ratio
            - angle
            - angle of optical rotation
            - angular velocity
            - area
            - attenuation coefficient
            - biological potency
            - bulb volume
            - bulk volume
            - cell path length
            - circularity
            - coefficient of determination
            - compartment temperature
            - concentration
            - container diameter
            - container height
            - count
            - count fraction
            - cumulative count
            - cycle count
            - degassed sample weight
            - deviation
            - diameter
            - dielectric polarization
            - differential count
            - dilution factor
            - dilution volume
            - dispensed volume
            - dispensing duration
            - duration
            - eccentricity
            - elapsed time
            - elapsed volume
            - electric charge
            - electric conductance
            - electric conductivity
            - electric current
            - electric impedance
            - electric resistance
            - electric resistivity
            - end height
            - energy (datum)
            - enthalpy
            - enthalpy of fusion
            - enthalpy of sublimation
            - enthalpy of vaporization
            - equilibration time
            - fill depth
            - flow rate
            - flow ratio
            - fluorescence
            - force
            - frequency
            - gap length
            - hardness
            - heat capacity
            - heat flow
            - heat transfer coefficient
            - height
            - humidity
            - image height
            - image width
            - incident radiation angle
            - inner diameter
            - intensity
            - length
            - linear velocity
            - luminescence
            - mass
            - mass attenuation coefficient
            - mass change
            - mass change rate
            - mass concentration
            - mass fraction
            - match quality index
            - measurement chamber free space volume
            - molar attenuation coefficient
            - molar concentration
            - molar enthalpy of fusion
            - molar enthalpy of sublimation
            - molar enthalpy of vaporization
            - molar mass
            - molecular mass
            - negative partition count
            - number concentration
            - osmolality
            - partial pressure
            - particle size
            - path length
            - pCO2
            - peak analyte amount
            - pH
            - pharmaceutical strength
            - pixel count
            - plate heater temperature
            - plate temperature
            - plate well count
            - pO2
            - polarity
            - polymer length
            - population proportion
            - pore diameter
            - porosity
            - position count
            - positive partition count
            - power
            - pressure
            - probe volume
            - process quantification facet
            - protein attenuation coefficient
            - purity
            - quality quantification facet
            - quantification facet
            - quantity
            - quantity value
            - radius
            - rate
            - ratio quantification facet
            - reaction duration
            - reference material weight
            - reflectance
            - refractive index
            - relative abundance
            - relative humidity
            - relative intensity
            - relative permittivity
            - relative response
            - reservoir temperature
            - resonance
            - rotational speed
            - sample temperature
            - sample thickness
            - sample weight
            - sample width
            - sampling time
            - saturation vapor pressure
            - size (datum)
            - solvent reservoir temperature
            - specific enthalpy of fusion
            - specific enthalpy of sublimation
            - specific enthalpy of vaporization
            - specific heat capacity
            - specific rotation
            - specific surface area
            - start height
            - start volume
            - strain
            - stress
            - temperature
            - temperature rate
            - thermal conductance
            - thermal conductivity
            - thickness
            - torque
            - total partition count
            - transmittance
            - velocity
            - viscosity
            - voltage
            - volume
            - volume concentration
            - volume fraction
            - water mass concentration
            - water mass fraction
            - wavelength
            - wavenumber
            - weight loss
            - well volume
            - width
            - Young modulus
            description: The AFO quantification facet class this value is an instance of, given by its skos:prefLabel, verbatim (e.g. 'mass', 'mass concentration', 'flow rate', 'sample weight'). 179 classes of the AFO REC/2026/09 'quantification facet' branch.
            x-ngsi:
              type: Property
              model: http://purl.allotrope.org/ontologies/result#AFR_0001101
          numericValue:
            type: number
            description: 'QUDT ''has numeric value'': the number of the quantity value, in the given unit.'
            x-ngsi:
              type: Property
              model: http://qudt.org/schema/qudt#numericValue
          unit:
            type: string
            format: uri
            description: 'QUDT ''has unit'': IRI of the unit of measure, from the QUDT 1.1 unit vocabulary (http://qudt.org/vocab/unit#...) or the Allotrope QUDT extension (http://purl.allotrope.org/ontology/qudt-ext/unit#...), both distributed with AFO (qudt-ext REC/2026/09, 867 units), e.g. http://qudt.org/vocab/unit#DegreeCelsius.'
            x-ngsi:
              type: Property
              model: http://qudt.org/schema/qudt#unit
          standardUncertainty:
            type: number
            description: The standard uncertainty of a quantity is the estimated standard deviation of the mean taken from a series of measurements. [QUDT] Same unit as numericValue.
            x-ngsi:
              type: Property
              model: http://qudt.org/schema/qudt#standardUncertainty
        required:
        - quantity
        - numericValue
        - unit
      description: 'AFO ''process quantified by'': Relation of some process that is quantified by some quantity value which expresses its duration relative to other process or a temporal aggregation function on the quantification of a quality of some participant over this duration. [Allotrope] Flattened: in AFO the bearer is quantified by a quantity value (qudt:QuantityValue, typed with an AFO quantification facet class) that has a numeric value and a unit; here each item gives that class (quantity), numericValue, unit and optionally standardUncertainty. Typical uses: process parameters and settings such as flow rate, temperature, injected volume or detection wavelength.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/property#AFX_0002686
  type: object
  description: A processual entity that realizes a plan which is the concretization of a plan specification. [IAO] (AFO REC/2026/09 class 'planned process', http://purl.obolibrary.org/obo/OBI_0000011. The entity type is the PascalCase form of the AFO skos:prefLabel; attribute names are the camelCase form of the prefLabels of the AFO relations and facet classes they stand for.)
  required:
  - id
  - type
  - afoClass
  x-version: 0.0.1
  x-model-tags: AFO,Allotrope,Laboratory,Assay,Measurement,Process
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/PlannedProcess/schema.json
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

#### PlannedProcess NGSI-v2 key-values Example

Here is an example of a PlannedProcess in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01",
  "type": "PlannedProcess",
  "name": "Assay of acetaminophen, injection 1 of SMP-2026-0457-A",
  "afoClass": [
    "liquid chromatography"
  ],
  "measurementIdentifier": "MEAS-2026-1112-0457-01",
  "startTime": "2026-11-12T09:15:00Z",
  "endTime": "2026-11-12T09:23:00Z",
  "analyst": "analyst-07",
  "hasMaterialInput": [
    "urn:ngsi-ld:PortionOfMaterial:smp-2026-0457-a"
  ],
  "hasParticipant": [
    "urn:ngsi-ld:Device:lc-qc-03"
  ],
  "hasDataOutput": [
    "urn:ngsi-ld:AssayResult:ad-2026-1112-0457-01"
  ],
  "hasPrescription": "urn:ngsi-ld:AnalyticalMethod:am-hplc-apap-003",
  "processQuantifiedBy": [
    {
      "quantity": "flow rate",
      "numericValue": 1.0,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#MilliliterPerMinute"
    },
    {
      "quantity": "compartment temperature",
      "numericValue": 30,
      "unit": "http://qudt.org/vocab/unit#DegreeCelsius"
    },
    {
      "quantity": "dispensed volume",
      "numericValue": 10,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Microliter"
    },
    {
      "quantity": "wavelength",
      "numericValue": 243,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Nanometer"
    }
  ],
  "source": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/"
}
```

</details>

#### PlannedProcess NGSI-v2 normalized Example

Here is an example of a PlannedProcess in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01",
  "type": "PlannedProcess",
  "name": {
    "type": "Text",
    "value": "Assay of acetaminophen, injection 1 of SMP-2026-0457-A"
  },
  "afoClass": {
    "type": "StructuredValue",
    "value": [
      "liquid chromatography"
    ]
  },
  "measurementIdentifier": {
    "type": "Text",
    "value": "MEAS-2026-1112-0457-01"
  },
  "startTime": {
    "type": "DateTime",
    "value": "2026-11-12T09:15:00Z"
  },
  "endTime": {
    "type": "DateTime",
    "value": "2026-11-12T09:23:00Z"
  },
  "analyst": {
    "type": "Text",
    "value": "analyst-07"
  },
  "hasMaterialInput": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PortionOfMaterial:smp-2026-0457-a"
    ]
  },
  "hasParticipant": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Device:lc-qc-03"
    ]
  },
  "hasDataOutput": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:AssayResult:ad-2026-1112-0457-01"
    ]
  },
  "hasPrescription": {
    "type": "URL",
    "value": "urn:ngsi-ld:AnalyticalMethod:am-hplc-apap-003"
  },
  "processQuantifiedBy": {
    "type": "StructuredValue",
    "value": [
      {
        "quantity": "flow rate",
        "numericValue": 1.0,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#MilliliterPerMinute"
      },
      {
        "quantity": "compartment temperature",
        "numericValue": 30,
        "unit": "http://qudt.org/vocab/unit#DegreeCelsius"
      },
      {
        "quantity": "dispensed volume",
        "numericValue": 10,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Microliter"
      },
      {
        "quantity": "wavelength",
        "numericValue": 243,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Nanometer"
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/"
  }
}
```

</details>

#### PlannedProcess NGSI-LD key-values Example

Here is an example of a PlannedProcess in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01",
  "type": "PlannedProcess",
  "name": "Assay of acetaminophen, injection 1 of SMP-2026-0457-A",
  "afoClass": [
    "liquid chromatography"
  ],
  "measurementIdentifier": "MEAS-2026-1112-0457-01",
  "startTime": "2026-11-12T09:15:00Z",
  "endTime": "2026-11-12T09:23:00Z",
  "analyst": "analyst-07",
  "hasMaterialInput": [
    "urn:ngsi-ld:PortionOfMaterial:smp-2026-0457-a"
  ],
  "hasParticipant": [
    "urn:ngsi-ld:Device:lc-qc-03"
  ],
  "hasDataOutput": [
    "urn:ngsi-ld:AssayResult:ad-2026-1112-0457-01"
  ],
  "hasPrescription": "urn:ngsi-ld:AnalyticalMethod:am-hplc-apap-003",
  "processQuantifiedBy": [
    {
      "quantity": "flow rate",
      "numericValue": 1.0,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#MilliliterPerMinute"
    },
    {
      "quantity": "compartment temperature",
      "numericValue": 30,
      "unit": "http://qudt.org/vocab/unit#DegreeCelsius"
    },
    {
      "quantity": "dispensed volume",
      "numericValue": 10,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Microliter"
    },
    {
      "quantity": "wavelength",
      "numericValue": 243,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Nanometer"
    }
  ],
  "source": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/PlannedProcess/context.jsonld"
  ]
}
```

</details>

#### PlannedProcess NGSI-LD normalized Example

Here is an example of a PlannedProcess in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01",
  "type": "PlannedProcess",
  "name": {
    "type": "Property",
    "value": "Assay of acetaminophen, injection 1 of SMP-2026-0457-A"
  },
  "afoClass": {
    "type": "Property",
    "value": [
      "liquid chromatography"
    ]
  },
  "measurementIdentifier": {
    "type": "Property",
    "value": "MEAS-2026-1112-0457-01"
  },
  "startTime": {
    "type": "Property",
    "value": "2026-11-12T09:15:00Z"
  },
  "endTime": {
    "type": "Property",
    "value": "2026-11-12T09:23:00Z"
  },
  "analyst": {
    "type": "Property",
    "value": "analyst-07"
  },
  "hasMaterialInput": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PortionOfMaterial:smp-2026-0457-a"
    ]
  },
  "hasParticipant": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Device:lc-qc-03"
    ]
  },
  "hasDataOutput": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:AssayResult:ad-2026-1112-0457-01"
    ]
  },
  "hasPrescription": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:AnalyticalMethod:am-hplc-apap-003"
  },
  "processQuantifiedBy": {
    "type": "Property",
    "value": [
      {
        "quantity": "flow rate",
        "numericValue": 1.0,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#MilliliterPerMinute"
      },
      {
        "quantity": "compartment temperature",
        "numericValue": 30,
        "unit": "http://qudt.org/vocab/unit#DegreeCelsius"
      },
      {
        "quantity": "dispensed volume",
        "numericValue": 10,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Microliter"
      },
      {
        "quantity": "wavelength",
        "numericValue": 243,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Nanometer"
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/PlannedProcess/context.jsonld"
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
