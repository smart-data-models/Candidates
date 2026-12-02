<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Assay
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A planned process that has the objective to produce information about a material entity (the evaluant) by examining it. (PMD Core Ontology 3.1.2 class 'assay', http://purl.obolibrary.org/obo/OBI_0000070. Entity type and attribute names are the PascalCase / camelCase forms of the English rdfs:labels; context.jsonld maps them to the PMDco, BFO, RO, IAO and OBI IRIs.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Assay'
- `name[string]`: The name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `pmdClass[array]`: Not a PMDco term (Smart Data Models addition) standing for rdf:type: the PMDco classes this entity is an instance of, given by their English rdfs:label, verbatim. Enum of the 62 non-deprecated classes of the 'assay' branch (obo:OBI_0000070, the root and all subclasses in PMDco 3.1.2, including subclasses that PMDco only states through owl:intersectionOf). Several values are allowed (e.g. a material that is both 'steel' and 'structural material').
- `hasSpecifiedInput[array]`: PMDco 'has specified input': The inverse property of is specified input of Points to the Object (test piece) or Material entities examined (the evaluant). Model: [http://purl.obolibrary.org/obo/OBI_0000293](http://purl.obolibrary.org/obo/OBI_0000293)
- `hasSpecifiedOutput[array]`: PMDco 'has specified output': The inverse property of is specified output of Points to the MeasurementDatum entities that the assay produces. Model: [http://purl.obolibrary.org/obo/OBI_0000299](http://purl.obolibrary.org/obo/OBI_0000299)
- `hasParticipant[array]`: PMDco 'has participant': a relation between a process and a continuant, in which the continuant is somehow involved in the process Points to Device entities (and agents such as Organization entities) that take part in the process. Model: [http://purl.obolibrary.org/obo/RO_0000057](http://purl.obolibrary.org/obo/RO_0000057)
- `hasProcessAttribute[array]`: PMDco 'has process attribute': A relation between a process and a process attribute that depends on it. Flattened: each item gives the process attribute class (e.g. heating rate, deformation speed), the number and the unit. Model: [https://w3id.org/pmd/co/PMD_0000009](https://w3id.org/pmd/co/PMD_0000009)
- `hasFirstInstant[string]`: PMDco/BFO 'has first instant': the first instant of the temporal interval that the process occupies. Flattened from the PMDco 'temporal region' pattern (process occupies temporal region, which has first/last instant, given by time:inXSDDateTime). ISO 8601 date-time, or a date when only the day is known. Model: [http://purl.obolibrary.org/obo/BFO_0000222](http://purl.obolibrary.org/obo/BFO_0000222)
- `hasLastInstant[string]`: PMDco/BFO 'has last instant': the last instant of the temporal interval that the process occupies. Flattened from the PMDco 'temporal region' pattern (process occupies temporal region, which has first/last instant, given by time:inXSDDateTime). ISO 8601 date-time, or a date when only the day is known. Model: [http://purl.obolibrary.org/obo/BFO_0000224](http://purl.obolibrary.org/obo/BFO_0000224)
- `precededBy[array]`: PMDco 'preceded by': x is preceded by y if and only if the time point at which y ends is before or equivalent to the time point at which x starts. Formally: x preceded by y iff ω(y) &lt;= α(x), where α is a function that maps a process to a start point, and ω is a function that maps a process to an end point. Points to ManufacturingProcess or Assay entities that come before this one in a process chain. Model: [http://purl.obolibrary.org/obo/BFO_0000062](http://purl.obolibrary.org/obo/BFO_0000062)
- `precedes[array]`: PMDco 'precedes': x precedes y if and only if the time point at which x ends is before or equivalent to the time point at which y starts. Formally: x precedes y iff ω(x) &lt;= α(y), where α is a function that maps a process to a start point, and ω is a function that maps a process to an end point. Points to ManufacturingProcess or Assay entities that come after this one in a process chain. Model: [http://purl.obolibrary.org/obo/BFO_0000063](http://purl.obolibrary.org/obo/BFO_0000063)
- `isSubjectOf[array]`: PMDco 'is subject of': Inverse of 'is about'. Flattened: in PMDco the process is subject of (and realizes a plan that concretizes) a directive information entity such as a test standard or a plan specification; here each item is the title or designation of that document (e.g. DIN EN ISO 6892-1). Model: [https://w3id.org/pmd/co/PMD_0000004](https://w3id.org/pmd/co/PMD_0000004)
- `assayMeasuresCharacteristic[array]`: PMDco 'assay measures characteristic': A relation between an assay and a characteristic, in which the assay generates a data item which is a measure of a characteristic. Given as the characteristic classes (English rdfs:label) measured, e.g. ultimate tensile strength. Model: [http://purl.obolibrary.org/obo/RO_0009006](http://purl.obolibrary.org/obo/RO_0009006)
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
Assay:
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
      - Assay
      description: NGSI-LD Entity type. It must be equal to 'Assay'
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
        - acoustical property analyzing process
        - adhesion testing process
        - assay
        - bending testing process
        - biocompatibility analyzing process
        - biological property analyzing process
        - chemical composition analyzing process
        - chemical property analyzing process
        - chromatography process
        - compression testing process
        - creep testing process
        - differential scanning calorimetry process
        - differential thermal analysis process
        - dimension measuring process
        - dynamic mechanical analysis process
        - electrical property analyzing process
        - electron microscopy
        - electron spectroscopy
        - fatigue testing process
        - fracture toughness testing process
        - gas chromatography process
        - gel permeation chromatography process
        - gravimetrical analyzing process
        - hardness testing process
        - high-performance liquid chromatography process
        - impact testing process
        - ion exchange chromatography process
        - ion microscopy
        - ion spectroscopy
        - laser spectroscopy
        - light microscopy
        - magneto electrical property analyzing process
        - mass spectrometry
        - mechanical property analyzing process
        - microscopy process
        - nanoindentation process
        - optical microscopy
        - optical property analyzing process
        - rheological property analyzing process
        - rheometry
        - scratch testing process
        - shear testing process
        - single fatigue testing process
        - spalling testing process
        - spectroscopy process
        - structural property analyzing process
        - supercritical fluid chromatography process
        - tensile testing process
        - thermal conductivity measurement process
        - thermal property analyzing process
        - thermogravimetric analysis process
        - thermomechanical analysis process
        - thin-layer chromatography process
        - torsion testing process
        - viscometry
        - wear testing process
        - x-ray analyzing process
        - x-ray computed tomography
        - x-ray diffraction process
        - x-ray mapping
        - x-ray microanalysis
        - x-ray spectroscopy
      description: 'Not a PMDco term (Smart Data Models addition) standing for rdf:type: the PMDco classes this entity is an instance of, given by their English rdfs:label, verbatim. Enum of the 62 non-deprecated classes of the ''assay'' branch (obo:OBI_0000070, the root and all subclasses in PMDco 3.1.2, including subclasses that PMDco only states through owl:intersectionOf). Several values are allowed (e.g. a material that is both ''steel'' and ''structural material'').'
      x-ngsi:
        type: Property
    hasSpecifiedInput:
      type: array
      items:
        type: string
        format: uri
      description: 'PMDco ''has specified input'': The inverse property of is specified input of Points to the Object (test piece) or Material entities examined (the evaluant).'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/OBI_0000293
    hasSpecifiedOutput:
      type: array
      items:
        type: string
        format: uri
      description: 'PMDco ''has specified output'': The inverse property of is specified output of Points to the MeasurementDatum entities that the assay produces.'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/OBI_0000299
    hasParticipant:
      type: array
      items:
        type: string
        format: uri
      description: 'PMDco ''has participant'': a relation between a process and a continuant, in which the continuant is somehow involved in the process Points to Device entities (and agents such as Organization entities) that take part in the process.'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/RO_0000057
    hasProcessAttribute:
      type: array
      items:
        type: object
        properties:
          processAttribute:
            type: string
            enum:
            - activation energy
            - aging temperature
            - cooling rate
            - deformation speed
            - diffusion flux
            - driving force
            - electric current
            - entropy generation rate
            - flow rate
            - flux
            - force rate
            - frequency
            - growth rate
            - half-life
            - heating rate
            - luminous intensity
            - mass flow rate
            - mechanical impulse
            - phase velocity
            - physical rate quality
            - process attribute
            - radiant energy flux
            - rate
            - speed
            - temperature profile
            - wavelength
            description: 'Not a PMDco term (Smart Data Models addition) standing for rdf:type: the English rdfs:label of the PMDco process attribute class, one of the 26 classes under ''process attribute'' (pmd:PMD_0000008).'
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
        - processAttribute
        - hasSpecifiedNumericValue
      description: 'PMDco ''has process attribute'': A relation between a process and a process attribute that depends on it. Flattened: each item gives the process attribute class (e.g. heating rate, deformation speed), the number and the unit.'
      x-ngsi:
        type: Property
        model: https://w3id.org/pmd/co/PMD_0000009
    hasFirstInstant:
      type: string
      anyOf:
      - format: date-time
      - format: date
      description: 'PMDco/BFO ''has first instant'': the first instant of the temporal interval that the process occupies. Flattened from the PMDco ''temporal region'' pattern (process occupies temporal region, which has first/last instant, given by time:inXSDDateTime). ISO 8601 date-time, or a date when only the day is known.'
      x-ngsi:
        type: Property
        model: http://purl.obolibrary.org/obo/BFO_0000222
    hasLastInstant:
      type: string
      anyOf:
      - format: date-time
      - format: date
      description: 'PMDco/BFO ''has last instant'': the last instant of the temporal interval that the process occupies. Flattened from the PMDco ''temporal region'' pattern (process occupies temporal region, which has first/last instant, given by time:inXSDDateTime). ISO 8601 date-time, or a date when only the day is known.'
      x-ngsi:
        type: Property
        model: http://purl.obolibrary.org/obo/BFO_0000224
    precededBy:
      type: array
      items:
        type: string
        format: uri
      description: 'PMDco ''preceded by'': x is preceded by y if and only if the time point at which y ends is before or equivalent to the time point at which x starts. Formally: x preceded by y iff ω(y) <= α(x), where α is a function that maps a process to a start point, and ω is a function that maps a process to an end point. Points to ManufacturingProcess or Assay entities that come before this one in a process chain.'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/BFO_0000062
    precedes:
      type: array
      items:
        type: string
        format: uri
      description: 'PMDco ''precedes'': x precedes y if and only if the time point at which x ends is before or equivalent to the time point at which y starts. Formally: x precedes y iff ω(x) <= α(y), where α is a function that maps a process to a start point, and ω is a function that maps a process to an end point. Points to ManufacturingProcess or Assay entities that come after this one in a process chain.'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/BFO_0000063
    isSubjectOf:
      type: array
      items:
        type: string
      description: 'PMDco ''is subject of'': Inverse of ''is about''. Flattened: in PMDco the process is subject of (and realizes a plan that concretizes) a directive information entity such as a test standard or a plan specification; here each item is the title or designation of that document (e.g. DIN EN ISO 6892-1).'
      x-ngsi:
        type: Property
        model: https://w3id.org/pmd/co/PMD_0000004
    assayMeasuresCharacteristic:
      type: array
      items:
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
      description: 'PMDco ''assay measures characteristic'': A relation between an assay and a characteristic, in which the assay generates a data item which is a measure of a characteristic. Given as the characteristic classes (English rdfs:label) measured, e.g. ultimate tensile strength.'
      x-ngsi:
        type: Property
        model: http://purl.obolibrary.org/obo/RO_0009006
  type: object
  description: A planned process that has the objective to produce information about a material entity (the evaluant) by examining it. (PMD Core Ontology 3.1.2 class 'assay', http://purl.obolibrary.org/obo/OBI_0000070. Entity type and attribute names are the PascalCase / camelCase forms of the English rdfs:labels; context.jsonld maps them to the PMDco, BFO, RO, IAO and OBI IRIs.)
  required:
  - id
  - type
  - pmdClass
  x-version: 0.0.1
  x-model-tags: PMDco,Testing,Characterisation,MechanicalTesting,OBI
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/Assay/schema.json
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

#### Assay NGSI-v2 key-values Example

Here is an example of a Assay in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2",
  "type": "Assay",
  "name": "Tensile test pmdao-tto-tt-S355-2 on test piece Zx2",
  "description": "Tensile test at room temperature (20 degC) according to DIN EN ISO 6892-1, extensometer removed after 3.9 % strain, no increase of test speed. Performed at BAM, Berlin, project PMDao-onto_1.",
  "pmdClass": [
    "tensile testing process"
  ],
  "hasSpecifiedInput": [
    "urn:ngsi-ld:Object:bam-s355-testpiece-zx2"
  ],
  "hasSpecifiedOutput": [
    "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-ReH",
    "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-Rm",
    "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-E",
    "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-A",
    "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-Z"
  ],
  "hasParticipant": [
    "urn:ngsi-ld:Device:bam-instron-4505-h2486",
    "urn:ngsi-ld:Device:bam-hbm-extensometer-28023",
    "urn:ngsi-ld:Organization:bam"
  ],
  "assayMeasuresCharacteristic": [
    "upper yield strength",
    "ultimate tensile strength",
    "elastic modulus",
    "percentage elongation after fracture",
    "percentage reduction of area"
  ],
  "hasProcessAttribute": [
    {
      "processAttribute": "deformation speed",
      "hasSpecifiedNumericValue": 0.00025,
      "hasMeasurementUnitLabel": "http://qudt.org/vocab/unit/PER-SEC"
    }
  ],
  "hasFirstInstant": "2021-02-22",
  "hasLastInstant": "2021-02-22",
  "precededBy": [
    "urn:ngsi-ld:ManufacturingProcess:bam-s355-testpiece-preparation"
  ],
  "isSubjectOf": [
    "DIN EN ISO 6892-1"
  ],
  "source": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
}
```

</details>

#### Assay NGSI-v2 normalized Example

Here is an example of a Assay in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2",
  "type": "Assay",
  "name": {
    "type": "Text",
    "value": "Tensile test pmdao-tto-tt-S355-2 on test piece Zx2"
  },
  "description": {
    "type": "Text",
    "value": "Tensile test at room temperature (20 degC) according to DIN EN ISO 6892-1, extensometer removed after 3.9 % strain, no increase of test speed. Performed at BAM, Berlin, project PMDao-onto_1."
  },
  "pmdClass": {
    "type": "StructuredValue",
    "value": [
      "tensile testing process"
    ]
  },
  "hasSpecifiedInput": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Object:bam-s355-testpiece-zx2"
    ]
  },
  "hasSpecifiedOutput": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-ReH",
      "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-Rm",
      "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-E",
      "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-A",
      "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-Z"
    ]
  },
  "hasParticipant": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Device:bam-instron-4505-h2486",
      "urn:ngsi-ld:Device:bam-hbm-extensometer-28023",
      "urn:ngsi-ld:Organization:bam"
    ]
  },
  "assayMeasuresCharacteristic": {
    "type": "StructuredValue",
    "value": [
      "upper yield strength",
      "ultimate tensile strength",
      "elastic modulus",
      "percentage elongation after fracture",
      "percentage reduction of area"
    ]
  },
  "hasProcessAttribute": {
    "type": "StructuredValue",
    "value": [
      {
        "processAttribute": "deformation speed",
        "hasSpecifiedNumericValue": 0.00025,
        "hasMeasurementUnitLabel": "http://qudt.org/vocab/unit/PER-SEC"
      }
    ]
  },
  "hasFirstInstant": {
    "type": "Text",
    "value": "2021-02-22"
  },
  "hasLastInstant": {
    "type": "Text",
    "value": "2021-02-22"
  },
  "precededBy": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ManufacturingProcess:bam-s355-testpiece-preparation"
    ]
  },
  "isSubjectOf": {
    "type": "StructuredValue",
    "value": [
      "DIN EN ISO 6892-1"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
  }
}
```

</details>

#### Assay NGSI-LD key-values Example

Here is an example of a Assay in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2",
  "type": "Assay",
  "name": "Tensile test pmdao-tto-tt-S355-2 on test piece Zx2",
  "description": "Tensile test at room temperature (20 degC) according to DIN EN ISO 6892-1, extensometer removed after 3.9 % strain, no increase of test speed. Performed at BAM, Berlin, project PMDao-onto_1.",
  "pmdClass": [
    "tensile testing process"
  ],
  "hasSpecifiedInput": [
    "urn:ngsi-ld:Object:bam-s355-testpiece-zx2"
  ],
  "hasSpecifiedOutput": [
    "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-ReH",
    "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-Rm",
    "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-E",
    "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-A",
    "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-Z"
  ],
  "hasParticipant": [
    "urn:ngsi-ld:Device:bam-instron-4505-h2486",
    "urn:ngsi-ld:Device:bam-hbm-extensometer-28023",
    "urn:ngsi-ld:Organization:bam"
  ],
  "assayMeasuresCharacteristic": [
    "upper yield strength",
    "ultimate tensile strength",
    "elastic modulus",
    "percentage elongation after fracture",
    "percentage reduction of area"
  ],
  "hasProcessAttribute": [
    {
      "processAttribute": "deformation speed",
      "hasSpecifiedNumericValue": 0.00025,
      "hasMeasurementUnitLabel": "http://qudt.org/vocab/unit/PER-SEC"
    }
  ],
  "hasFirstInstant": "2021-02-22",
  "hasLastInstant": "2021-02-22",
  "precededBy": [
    "urn:ngsi-ld:ManufacturingProcess:bam-s355-testpiece-preparation"
  ],
  "isSubjectOf": [
    "DIN EN ISO 6892-1"
  ],
  "source": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/Assay/context.jsonld"
  ]
}
```

</details>

#### Assay NGSI-LD normalized Example

Here is an example of a Assay in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2",
  "type": "Assay",
  "name": {
    "type": "Property",
    "value": "Tensile test pmdao-tto-tt-S355-2 on test piece Zx2"
  },
  "description": {
    "type": "Property",
    "value": "Tensile test at room temperature (20 degC) according to DIN EN ISO 6892-1, extensometer removed after 3.9 % strain, no increase of test speed. Performed at BAM, Berlin, project PMDao-onto_1."
  },
  "pmdClass": {
    "type": "Property",
    "value": [
      "tensile testing process"
    ]
  },
  "hasSpecifiedInput": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Object:bam-s355-testpiece-zx2"
    ]
  },
  "hasSpecifiedOutput": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-ReH",
      "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-Rm",
      "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-E",
      "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-A",
      "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-Z"
    ]
  },
  "hasParticipant": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Device:bam-instron-4505-h2486",
      "urn:ngsi-ld:Device:bam-hbm-extensometer-28023",
      "urn:ngsi-ld:Organization:bam"
    ]
  },
  "assayMeasuresCharacteristic": {
    "type": "Property",
    "value": [
      "upper yield strength",
      "ultimate tensile strength",
      "elastic modulus",
      "percentage elongation after fracture",
      "percentage reduction of area"
    ]
  },
  "hasProcessAttribute": {
    "type": "Property",
    "value": [
      {
        "processAttribute": "deformation speed",
        "hasSpecifiedNumericValue": 0.00025,
        "hasMeasurementUnitLabel": "http://qudt.org/vocab/unit/PER-SEC"
      }
    ]
  },
  "hasFirstInstant": {
    "type": "Property",
    "value": "2021-02-22"
  },
  "hasLastInstant": {
    "type": "Property",
    "value": "2021-02-22"
  },
  "precededBy": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ManufacturingProcess:bam-s355-testpiece-preparation"
    ]
  },
  "isSubjectOf": {
    "type": "Property",
    "value": [
      "DIN EN ISO 6892-1"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/Assay/context.jsonld"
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
