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
Global description: **A device is an object that is designed to perform a specific function or task involving measurement, manipulation, processing, or analysis. (PMD Core Ontology 3.1.2 class 'device', https://w3id.org/pmd/co/PMD_0000602. Entity type and attribute names are the PascalCase / camelCase forms of the English rdfs:labels; context.jsonld maps them to the PMDco, BFO, RO, IAO and OBI IRIs.)**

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
- `pmdClass[array]`: Not a PMDco term (Smart Data Models addition) standing for rdf:type: the PMDco classes this entity is an instance of, given by their English rdfs:label, verbatim. Enum of the 107 non-deprecated classes of the 'device' branch (pmd:PMD_0000602, the root and all subclasses in PMDco 3.1.2, including subclasses that PMDco only states through owl:intersectionOf). Several values are allowed (e.g. a material that is both 'steel' and 'structural material').
- `denotedBy[array]`: PMDco 'denoted by': inverse of the relation 'denotes' Flattened from the PMDco 'device identifier' pattern: the entity is denoted by an identifier (or symbol, or textual entity) that has value a literal. Each item gives the identifier class, the literal and optionally a label. Model: [http://purl.obolibrary.org/obo/IAO_0000235](http://purl.obolibrary.org/obo/IAO_0000235)
- `isManufacturedBy[uri]`: PMDco 'is_manufactured_by': c is_manufactured_by o means that there was a process p in which c was built in which a person, or set of people or machines did the work(bore the Manufacturer Role, and those people/and or machines were members or of directed by the organization to do this. Points to the manufacturer of the device (e.g. an Organization entity). Model: [http://purl.obolibrary.org/obo/OBI_0000304](http://purl.obolibrary.org/obo/OBI_0000304)
- `hasCharacteristic[array]`: PMDco 'has characteristic': Inverse of characteristic_of Flattened: in PMDco the bearer has a characteristic (an instance of a quality/property class), whose value is given by a scalar value specification (has value specification / specifies value of) with a number and a unit. Here each item gives the characteristic class, the number and the unit. Typical uses: device qualities such as mass or dimensions. Model: [http://purl.obolibrary.org/obo/RO_0000053](http://purl.obolibrary.org/obo/RO_0000053)
- `participatesIn[array]`: PMDco 'participates in': a relation between a continuant and a process, in which the continuant is somehow involved in the process Points to ManufacturingProcess or Assay entities in which the device takes part. Model: [http://purl.obolibrary.org/obo/RO_0000056](http://purl.obolibrary.org/obo/RO_0000056)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `pmdClass`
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
    pmdClass:
      type: array
      minItems: 1
      uniqueItems: true
      items:
        type: string
        enum:
        - 3d printer
        - additive manufacturing device
        - atomic force microscope
        - bandsaw
        - bending testing machine
        - caliper
        - chromatography system
        - circular saw
        - circular table saw
        - cleaning device
        - cnc machine
        - cnc welding machine
        - coating device
        - colorimeter
        - compounding machine
        - compression testing machine
        - computing device
        - creep testing machine
        - cryogenic freezer
        - cutting device
        - device
        - differential scanning calorimeter
        - differential thermal analyzer
        - drilling machine
        - dynamic mechanical analyzer
        - electron beam welding machine
        - electron microscope
        - environmental chamber
        - extensometer
        - fatigue testing machine
        - flow cytometer
        - forming machine
        - furnace
        - gas chromatography system
        - gel permeation chromatography system
        - gravimetric analyzer
        - grinding machine
        - grips
        - hacksaw
        - hand circular saw
        - hand held device
        - handsaw
        - hardness tester
        - hardness testing machine
        - heat treatment device
        - high performance liquid chromatography system
        - high temperature gas chromatography system
        - induction furnace
        - injection molding machine
        - ion exchange chromatography system
        - ion microscope
        - ion spectrometer
        - irradiation device
        - joining device
        - knife
        - lasercutter
        - lathe
        - load cell
        - magnetizing device
        - mass spectrometer
        - melting furnace
        - micrometer gauge
        - microscope
        - microtome
        - milling machine
        - mould
        - optical microscope
        - optical profilometer
        - pair of scissors
        - polishing machine
        - precision lathe
        - rheometer
        - rolling mill
        - rolling stand
        - saw
        - scanning electron microscope
        - scratch testing machine
        - shear testing machine
        - simulation device
        - sizing saw
        - slide
        - soldering device
        - spalling testing machine
        - spectrometer
        - stamping press
        - stretch straightener machine
        - supercritical fluid chromatography system
        - surface profilometer
        - temperature change device
        - tensile testing machine
        - thermocouple
        - thermocycler
        - thin layer chromatography system
        - torsion testing machine
        - transmission electron microscope
        - ultrasonic cleaner
        - ultraviolet visible spectrophotometer
        - viscometer
        - water purification system
        - waterjet cutter
        - wear testing machine
        - welding device
        - x-ray analyzer
        - x-ray computed tomography system
        - x-ray diffractometer
        - x-ray mapping device
        - x-ray microanalysis system
      description: 'Not a PMDco term (Smart Data Models addition) standing for rdf:type: the PMDco classes this entity is an instance of, given by their English rdfs:label, verbatim. Enum of the 107 non-deprecated classes of the ''device'' branch (pmd:PMD_0000602, the root and all subclasses in PMDco 3.1.2, including subclasses that PMDco only states through owl:intersectionOf). Several values are allowed (e.g. a material that is both ''steel'' and ''structural material'').'
      x-ngsi:
        type: Property
    denotedBy:
      type: array
      items:
        type: object
        properties:
          identifierClass:
            type: string
            enum:
            - identifier
            - symbol
            - textual entity
            description: 'Not a PMDco term: the class of the information entity that denotes the entity (IAO identifier, symbol or textual entity), English rdfs:label.'
            x-ngsi:
              type: Property
          hasValue:
            type: string
            description: 'PMDco ''has value'': data property that relates an information content entity to a literal'
            x-ngsi:
              type: Property
              model: https://w3id.org/pmd/co/PMD_0000006
          label:
            type: string
            description: What kind of identifier it is, e.g. serial number, inventory number, specimen number.
            x-ngsi:
              type: Property
              model: http://www.w3.org/2000/01/rdf-schema#label
        required:
        - identifierClass
        - hasValue
      description: 'PMDco ''denoted by'': inverse of the relation ''denotes'' Flattened from the PMDco ''device identifier'' pattern: the entity is denoted by an identifier (or symbol, or textual entity) that has value a literal. Each item gives the identifier class, the literal and optionally a label.'
      x-ngsi:
        type: Property
        model: http://purl.obolibrary.org/obo/IAO_0000235
    isManufacturedBy:
      type: string
      format: uri
      description: 'PMDco ''is_manufactured_by'': c is_manufactured_by o means that there was a process p in which c was built in which a person, or set of people or machines did the work(bore the Manufacturer Role, and those people/and or machines were members or of directed by the organization to do this. Points to the manufacturer of the device (e.g. an Organization entity).'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/OBI_0000304
    hasCharacteristic:
      type: array
      items:
        type: object
        properties:
          characteristic:
            type: string
            enum:
            - Brinell 2.5 62.5 ISO 6506
            - Burgers vector
            - Curie temperature
            - Gibbs energy
            - Helmholtz energy
            - Mohs hardness
            - Reynolds number
            - a portions property
            - a sites property
            - acoustic absorption coefficient
            - acoustic property
            - activity (thermodynamic)
            - adhesion
            - adhesion strength
            - adjustment device role
            - aggregated property
            - allotropy of an elemental crystal
            - an object aggregates property
            - an objects property
            - angle
            - angle of misalignment (crystallography)
            - anisotropic property
            - area
            - area fraction
            - area number density
            - atomic bond
            - atomistic property
            - auto-ignition temperature
            - average lamella thickness
            - averaged property
            - band gap
            - bioactive
            - biocompatible
            - biodegradability
            - bioinert
            - bioresorbable
            - birefringence
            - blank role
            - boiling point
            - brinell hardness
            - brittleness
            - bulk modulus
            - bulk property
            - calibration device role
            - catalytic disposition
            - characteristic material property
            - characterization property
            - chemical composition
            - chemical potential
            - chemical property
            - chromatography function
            - circumference
            - clamping pressure
            - classical mechanics property
            - coating application function
            - coating function
            - coefficient of friction
            - coercivity
            - complex modulus
            - composition
            - compressive force
            - contact angle
            - containing magnetic species
            - continuum property
            - cooling function
            - corrosion resistant
            - count per mass
            - count per volume
            - covalent bond
            - creep modulus
            - creep resistance
            - creep strain
            - creep stress
            - critical pressure
            - critical temperature
            - cross section area
            - crystal grain size
            - crystallographic texture
            - cubic property
            - cut function
            - datatransformation property
            - daughter phase role
            - defect density
            - defect role
            - depth
            - device role
            - diameter
            - dielectric constant
            - dielectric disposition
            - dielectric strength
            - diffusant role
            - diffusion coefficient
            - diffusion medium role
            - dimension measuring function
            - dispersion
            - disposition
            - disposition of a phase to transform
            - distance
            - dose equivalent
            - dry mass
            - ductile-brittle transition temperature
            - ductility
            - durability
            - dynamic modulus
            - dynamic viscosity
            - educt
            - elastic modulus
            - elastic strain
            - elastic strain energy
            - elasticity
            - electric charge
            - electric field strength
            - electric flux density
            - electric potential
            - electrical capacitance
            - electrical conductance
            - electrical conductivity
            - electrical resistance
            - electromagnetic property
            - electromotive force
            - elongation
            - emancipated property
            - emissivity
            - energy
            - engineering strain
            - engineering stress
            - enthalpy
            - enthalpy of vaporization
            - entropy
            - environmental temperature
            - eutectic point
            - evaluant role
            - extension
            - extensive property
            - extensometer gauge length
            - extentional viscosity
            - extinction coefficient
            - facetted property
            - fatigue strength
            - filler role
            - final gauge length after fracture
            - flame resistance
            - flammability
            - flash point
            - flexural modulus
            - flexural strength
            - fluid mechanics property
            - fluid permeability
            - fluid property
            - force
            - force measuring function
            - fraction property
            - fracture toughness
            - function
            - fundamental quality of matter
            - fundamental quality of system
            - gauge length
            - geometric relational quality
            - geometry shape
            - glass transition temperature
            - grain size
            - gravitational potential
            - hand holdable disposition
            - hardenable
            - hardness
            - heat capacity
            - heat transfer coefficient
            - heat treatment function
            - heating function
            - height
            - humidity
            - hydrogen bond
            - hydrostatic mechanical potential
            - impact energy
            - impact strength
            - indentation hardness
            - inductance
            - inner diameter
            - inorganic composition
            - intensive property
            - interatomic interaction energy
            - interface property
            - interface tension
            - internal energy
            - investigation agent role
            - ionic bond
            - irradiation function
            - isotropic property
            - joining function
            - kinematic viscosity
            - kinetic energy
            - laminate ply role
            - length
            - length fraction
            - length number density
            - length scale property
            - linear thermal expansion coefficient
            - long-range order
            - loss modulus
            - loss tangent
            - lower yield strength
            - lubricant role
            - luminous efficacy
            - macroscale property
            - magnetic boundary
            - magnetic flux
            - magnetic permeability
            - magnetic susceptibility
            - magnetizing function
            - malleability
            - manufacturer role
            - manufacturing function
            - manufacturing property
            - mass
            - mass concentration
            - mass density
            - mass fraction
            - material fatigue
            - material performance property
            - material product role
            - matrix role
            - maxiumum value property
            - measuring function
            - mechanical function
            - medical application role
            - medium role
            - medium-range order
            - melting enthalpy
            - melting function
            - melting point
            - member count
            - mesoscale property
            - metallic bond
            - microscale property
            - minimum value property
            - mixture boundary
            - molar fraction
            - molar heat capacity
            - monoclinic property
            - multiaxial strain
            - multiaxial strain potential
            - multiaxial stress
            - nanoscale property
            - nonlinear optical property
            - normal force
            - normal stress
            - normalized property
            - obstacle role
            - odor
            - optical absorptance
            - optical property
            - optical reflectance
            - optical refraction
            - optical transmittance
            - organic composition
            - original gauge length
            - orthotropic property
            - outer diameter
            - parallel force
            - parent phase role
            - per count property
            - per mass property
            - per mol property
            - per volume property
            - percentage elongation
            - percentage elongation after fracture
            - percentage extension
            - percentage permanent elongation
            - percentage permanent extension
            - percentage reduction of area
            - percentage total extension at fracture
            - perimeter
            - phase boundary (realization)
            - piezoelectric coefficient
            - pixel density
            - plan
            - plastic strain
            - plasticity
            - poisson's ratio
            - polymerisation monomer
            - polymorphism of crystal
            - porosity
            - potential
            - precipitate role
            - precursor role
            - pressure
            - pressure measuring function
            - product (chemical reaction)
            - property
            - property by bearer
            - quality
            - quantile property
            - radiant energy
            - radiant energy density
            - radiation absorption capability
            - radiation emission capability
            - radiation emitter
            - radiation reflection capability
            - radiation transmission capability
            - radiologic disposition
            - radius
            - range order
            - realizable entity
            - rebound hardness
            - reducing agent role
            - reflectivity
            - refractive index
            - relational property
            - relational quality
            - relative isotopic mass
            - resilience
            - resin role
            - role
            - sample role
            - sandwich core role
            - sandwich sheet role
            - saturation magnetization
            - scratch hardness
            - semiconductivity
            - shape
            - shape 3d
            - shear modulus
            - shear strength
            - shear stress
            - shear viscosity
            - short-range order
            - simulation entity role
            - soldering function
            - solute role
            - solvent role
            - sound insulation index
            - sound reflection coefficient
            - spatial extend
            - specific elastic modulus
            - specific energy
            - specific heat capacity
            - specific heat capacity (per mass)
            - specific mass energy
            - specific molar energy
            - specific strength
            - specific surface area
            - specific volume energy
            - specifically dependent continuant
            - speed of sound
            - state of matter boundary
            - statistical mechanics property
            - stiffness
            - storage modulus
            - strain
            - strain at break
            - strength
            - stress
            - stress relaxation
            - structural boundary
            - subject of adjustment role
            - subject of calibration role
            - sublimation point
            - superconductivity
            - surface energy
            - surface property
            - surface tension
            - symmetry property
            - temperature
            - temperature change function
            - temperature measuring function
            - temporal property
            - tensile force
            - testing function
            - thermal capacity
            - thermal conductance
            - thermal conductivity
            - thermal conductivity measuring function
            - thermal diffusivity
            - thermal expansion coefficient
            - thermal insulation
            - thermal potential
            - thermal property
            - thermal shock resistance
            - thermodynamic driving force
            - thermodynamic property
            - thickness
            - thrust
            - toughness
            - transversely isotropic property
            - triclinic property
            - triple point
            - true strain
            - true stress
            - ultimate compressive strength
            - ultimate tensile strength
            - unclassified property
            - uniaxial strain
            - uniaxial strain potential
            - uniaxial stress
            - upper yield strength
            - vapor pressure
            - viscoelasticity
            - viscosity
            - viscous fluid property
            - volume
            - volume fraction
            - volume per mass
            - volume viscosity
            - volumetric heat capacity
            - volumetric thermal expansion coefficient
            - waste role
            - water absorption
            - wear resistance
            - weathering resistance
            - weight
            - welding function
            - width
            - work hardening coefficient
            - workflow executor role
            - yield stress
            description: 'Not a PMDco term (Smart Data Models addition) standing for rdf:type of the characteristic: the rdfs:label (English, verbatim) of the PMDco/BFO class of the specifically dependent continuant (quality, property, disposition), one of the 415 non-deprecated classes under ''specifically dependent continuant'' (obo:BFO_0000020).'
            x-ngsi:
              type: Property
          hasSpecifiedNumericValue:
            type: number
            description: 'PMDco ''has specified numeric value'': A relation between a value specification and a number that quantifies it. The number of the scalar value specification.'
            x-ngsi:
              type: Property
              model: http://purl.obolibrary.org/obo/OBI_0001937
          hasMeasurementUnitLabel:
            type: string
            format: uri
            description: PMDco 'has measurement unit label'. The unit IRI. PMDco does not define units itself; its patterns use QUDT (http://qudt.org/vocab/unit/...) or UO units. QUDT unit IRIs are recommended, e.g. http://qudt.org/vocab/unit/MegaPA.
            x-ngsi:
              type: Property
              model: http://purl.obolibrary.org/obo/IAO_0000039
        required:
        - characteristic
        - hasSpecifiedNumericValue
      description: 'PMDco ''has characteristic'': Inverse of characteristic_of Flattened: in PMDco the bearer has a characteristic (an instance of a quality/property class), whose value is given by a scalar value specification (has value specification / specifies value of) with a number and a unit. Here each item gives the characteristic class, the number and the unit. Typical uses: device qualities such as mass or dimensions.'
      x-ngsi:
        type: Property
        model: http://purl.obolibrary.org/obo/RO_0000053
    participatesIn:
      type: array
      items:
        type: string
        format: uri
      description: 'PMDco ''participates in'': a relation between a continuant and a process, in which the continuant is somehow involved in the process Points to ManufacturingProcess or Assay entities in which the device takes part.'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/RO_0000056
  type: object
  description: A device is an object that is designed to perform a specific function or task involving measurement, manipulation, processing, or analysis. (PMD Core Ontology 3.1.2 class 'device', https://w3id.org/pmd/co/PMD_0000602. Entity type and attribute names are the PascalCase / camelCase forms of the English rdfs:labels; context.jsonld maps them to the PMDco, BFO, RO, IAO and OBI IRIs.)
  required:
  - id
  - type
  - pmdClass
  x-version: 0.0.1
  x-model-tags: PMDco,Materials,Device,TestingMachine,ManufacturingMachine
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/Device/schema.json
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
  "id": "urn:ngsi-ld:Device:bam-instron-4505-h2486",
  "type": "Device",
  "name": "Instron 4505 tensile testing machine (Maschine 1)",
  "description": "Universal testing machine used for the S355 tensile tests, with a 100 kN load cell; verified to DIN EN ISO 7500-1:2018 and DIN EN ISO 9513.",
  "pmdClass": [
    "tensile testing machine"
  ],
  "denotedBy": [
    {
      "identifierClass": "identifier",
      "hasValue": "h2486",
      "label": "serial number"
    },
    {
      "identifierClass": "textual entity",
      "hasValue": "Maschine 1",
      "label": "machine name"
    },
    {
      "identifierClass": "textual entity",
      "hasValue": "4505",
      "label": "model type"
    }
  ],
  "isManufacturedBy": "urn:ngsi-ld:Organization:instron",
  "participatesIn": [
    "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2"
  ],
  "source": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
}
```

</details>

#### Device NGSI-v2 normalized Example

Here is an example of a Device in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:bam-instron-4505-h2486",
  "type": "Device",
  "name": {
    "type": "Text",
    "value": "Instron 4505 tensile testing machine (Maschine 1)"
  },
  "description": {
    "type": "Text",
    "value": "Universal testing machine used for the S355 tensile tests, with a 100 kN load cell; verified to DIN EN ISO 7500-1:2018 and DIN EN ISO 9513."
  },
  "pmdClass": {
    "type": "StructuredValue",
    "value": [
      "tensile testing machine"
    ]
  },
  "denotedBy": {
    "type": "StructuredValue",
    "value": [
      {
        "identifierClass": "identifier",
        "hasValue": "h2486",
        "label": "serial number"
      },
      {
        "identifierClass": "textual entity",
        "hasValue": "Maschine 1",
        "label": "machine name"
      },
      {
        "identifierClass": "textual entity",
        "hasValue": "4505",
        "label": "model type"
      }
    ]
  },
  "isManufacturedBy": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organization:instron"
  },
  "participatesIn": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
  }
}
```

</details>

#### Device NGSI-LD key-values Example

Here is an example of a Device in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:bam-instron-4505-h2486",
  "type": "Device",
  "name": "Instron 4505 tensile testing machine (Maschine 1)",
  "description": "Universal testing machine used for the S355 tensile tests, with a 100 kN load cell; verified to DIN EN ISO 7500-1:2018 and DIN EN ISO 9513.",
  "pmdClass": [
    "tensile testing machine"
  ],
  "denotedBy": [
    {
      "identifierClass": "identifier",
      "hasValue": "h2486",
      "label": "serial number"
    },
    {
      "identifierClass": "textual entity",
      "hasValue": "Maschine 1",
      "label": "machine name"
    },
    {
      "identifierClass": "textual entity",
      "hasValue": "4505",
      "label": "model type"
    }
  ],
  "isManufacturedBy": "urn:ngsi-ld:Organization:instron",
  "participatesIn": [
    "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2"
  ],
  "source": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/Device/context.jsonld"
  ]
}
```

</details>

#### Device NGSI-LD normalized Example

Here is an example of a Device in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Device:bam-instron-4505-h2486",
  "type": "Device",
  "name": {
    "type": "Property",
    "value": "Instron 4505 tensile testing machine (Maschine 1)"
  },
  "description": {
    "type": "Property",
    "value": "Universal testing machine used for the S355 tensile tests, with a 100 kN load cell; verified to DIN EN ISO 7500-1:2018 and DIN EN ISO 9513."
  },
  "pmdClass": {
    "type": "Property",
    "value": [
      "tensile testing machine"
    ]
  },
  "denotedBy": {
    "type": "Property",
    "value": [
      {
        "identifierClass": "identifier",
        "hasValue": "h2486",
        "label": "serial number"
      },
      {
        "identifierClass": "textual entity",
        "hasValue": "Maschine 1",
        "label": "machine name"
      },
      {
        "identifierClass": "textual entity",
        "hasValue": "4505",
        "label": "model type"
      }
    ]
  },
  "isManufacturedBy": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organization:instron"
  },
  "participatesIn": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/Device/context.jsonld"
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
