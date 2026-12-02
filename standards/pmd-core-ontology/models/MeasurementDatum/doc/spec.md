<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: MeasurementDatum
========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A measurement datum is an information content entity that is a recording of the output of a measurement such as produced by a device. (PMD Core Ontology 3.1.2 class 'measurement datum', http://purl.obolibrary.org/obo/IAO_0000109. Entity type and attribute names are the PascalCase / camelCase forms of the English rdfs:labels; context.jsonld maps them to the PMDco, BFO, RO, IAO and OBI IRIs.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'MeasurementDatum'
- `name[string]`: The name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `isAbout[uri]`: PMDco 'is about': A (currently) primitive relation that relates an information artifact to an entity. Points to the Object or Material entity that was measured. Model: [http://purl.obolibrary.org/obo/IAO_0000136](http://purl.obolibrary.org/obo/IAO_0000136)
- `isQualityMeasurementOf[string]`: PMDco 'is quality measurement of': m is a quality measurement of q at t. When q is a quality, there is a measurement process p that has specified output m, a measurement datum, that is about q Flattened: the characteristic of the measured entity is given by its class (English rdfs:label), e.g. ultimate tensile strength. Model: [http://purl.obolibrary.org/obo/IAO_0000221](http://purl.obolibrary.org/obo/IAO_0000221)
- `hasValueSpecification[object]`: PMDco 'has value specification': A relation between an information content entity and a value specification that specifies its value. The scalar value specification (obo:OBI_0001931) of the measurement result: number, unit and the characteristic it specifies the value of. Model: [http://purl.obolibrary.org/obo/OBI_0001938](http://purl.obolibrary.org/obo/OBI_0001938)
  - `hasSpecifiedNumericValue[number]`: PMDco 'has specified numeric value': A relation between a value specification and a number that quantifies it. The number of the scalar value specification. Model: [http://purl.obolibrary.org/obo/OBI_0001937](http://purl.obolibrary.org/obo/OBI_0001937)
  - `hasMeasurementUnitLabel[uri]`: PMDco 'has measurement unit label'. The unit IRI. PMDco does not define units itself; its patterns use QUDT (http://qudt.org/vocab/unit/...) or UO units. QUDT unit IRIs are recommended, e.g. http://qudt.org/vocab/unit/MegaPA. Model: [http://purl.obolibrary.org/obo/IAO_0000039](http://purl.obolibrary.org/obo/IAO_0000039)
  - `specifiesValueOf[string]`: PMDco 'specifies value of': A relation between a value specification and an entity which the specification is about. Given as the characteristic class (English rdfs:label). Model: [http://purl.obolibrary.org/obo/OBI_0001927](http://purl.obolibrary.org/obo/OBI_0001927)
- `isSpecifiedOutputOf[uri]`: PMDco 'is specified output of': A relation between a completely executed planned process and a continuant participating in that process. The presence of the continuant at the end of the process is explicitly specified in the objective specification which the process realizes the concretization of. Points to the Assay entity that produced this datum. Model: [http://purl.obolibrary.org/obo/OBI_0000312](http://purl.obolibrary.org/obo/OBI_0000312)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `hasValueSpecification`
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
MeasurementDatum:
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
      - MeasurementDatum
      description: NGSI-LD Entity type. It must be equal to 'MeasurementDatum'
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
    isAbout:
      type: string
      format: uri
      description: 'PMDco ''is about'': A (currently) primitive relation that relates an information artifact to an entity. Points to the Object or Material entity that was measured.'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/IAO_0000136
    isQualityMeasurementOf:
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
      description: 'PMDco ''is quality measurement of'': m is a quality measurement of q at t. When q is a quality, there is a measurement process p that has specified output m, a measurement datum, that is about q Flattened: the characteristic of the measured entity is given by its class (English rdfs:label), e.g. ultimate tensile strength.'
      x-ngsi:
        type: Property
        model: http://purl.obolibrary.org/obo/IAO_0000221
    hasValueSpecification:
      type: object
      properties:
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
        specifiesValueOf:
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
          description: 'PMDco ''specifies value of'': A relation between a value specification and an entity which the specification is about. Given as the characteristic class (English rdfs:label).'
          x-ngsi:
            type: Property
            model: http://purl.obolibrary.org/obo/OBI_0001927
      required:
      - hasSpecifiedNumericValue
      description: 'PMDco ''has value specification'': A relation between an information content entity and a value specification that specifies its value. The scalar value specification (obo:OBI_0001931) of the measurement result: number, unit and the characteristic it specifies the value of.'
      x-ngsi:
        type: Property
        model: http://purl.obolibrary.org/obo/OBI_0001938
    isSpecifiedOutputOf:
      type: string
      format: uri
      description: 'PMDco ''is specified output of'': A relation between a completely executed planned process and a continuant participating in that process. The presence of the continuant at the end of the process is explicitly specified in the objective specification which the process realizes the concretization of. Points to the Assay entity that produced this datum.'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/OBI_0000312
  type: object
  description: A measurement datum is an information content entity that is a recording of the output of a measurement such as produced by a device. (PMD Core Ontology 3.1.2 class 'measurement datum', http://purl.obolibrary.org/obo/IAO_0000109. Entity type and attribute names are the PascalCase / camelCase forms of the English rdfs:labels; context.jsonld maps them to the PMDco, BFO, RO, IAO and OBI IRIs.)
  required:
  - id
  - type
  - hasValueSpecification
  x-version: 0.0.1
  x-model-tags: PMDco,Measurement,Characterisation,IAO
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/MeasurementDatum/schema.json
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

#### MeasurementDatum NGSI-v2 key-values Example

Here is an example of a MeasurementDatum in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-Rm",
  "type": "MeasurementDatum",
  "name": "Tensile strength Rm of test piece Zx2",
  "isAbout": "urn:ngsi-ld:Object:bam-s355-testpiece-zx2",
  "isQualityMeasurementOf": "ultimate tensile strength",
  "hasValueSpecification": {
    "hasSpecifiedNumericValue": 504,
    "hasMeasurementUnitLabel": "http://qudt.org/vocab/unit/MegaPA",
    "specifiesValueOf": "ultimate tensile strength"
  },
  "isSpecifiedOutputOf": "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2",
  "source": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
}
```

</details>

#### MeasurementDatum NGSI-v2 normalized Example

Here is an example of a MeasurementDatum in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-Rm",
  "type": "MeasurementDatum",
  "name": {
    "type": "Text",
    "value": "Tensile strength Rm of test piece Zx2"
  },
  "isAbout": {
    "type": "URL",
    "value": "urn:ngsi-ld:Object:bam-s355-testpiece-zx2"
  },
  "isQualityMeasurementOf": {
    "type": "Text",
    "value": "ultimate tensile strength"
  },
  "hasValueSpecification": {
    "type": "StructuredValue",
    "value": {
      "hasSpecifiedNumericValue": 504,
      "hasMeasurementUnitLabel": "http://qudt.org/vocab/unit/MegaPA",
      "specifiesValueOf": "ultimate tensile strength"
    }
  },
  "isSpecifiedOutputOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2"
  },
  "source": {
    "type": "Text",
    "value": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
  }
}
```

</details>

#### MeasurementDatum NGSI-LD key-values Example

Here is an example of a MeasurementDatum in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-Rm",
  "type": "MeasurementDatum",
  "name": "Tensile strength Rm of test piece Zx2",
  "isAbout": "urn:ngsi-ld:Object:bam-s355-testpiece-zx2",
  "isQualityMeasurementOf": "ultimate tensile strength",
  "hasValueSpecification": {
    "hasSpecifiedNumericValue": 504,
    "hasMeasurementUnitLabel": "http://qudt.org/vocab/unit/MegaPA",
    "specifiesValueOf": "ultimate tensile strength"
  },
  "isSpecifiedOutputOf": "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2",
  "source": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/MeasurementDatum/context.jsonld"
  ]
}
```

</details>

#### MeasurementDatum NGSI-LD normalized Example

Here is an example of a MeasurementDatum in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:MeasurementDatum:pmdao-tto-tt-S355-2-Rm",
  "type": "MeasurementDatum",
  "name": {
    "type": "Property",
    "value": "Tensile strength Rm of test piece Zx2"
  },
  "isAbout": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Object:bam-s355-testpiece-zx2"
  },
  "isQualityMeasurementOf": {
    "type": "Property",
    "value": "ultimate tensile strength"
  },
  "hasValueSpecification": {
    "type": "Property",
    "value": {
      "hasSpecifiedNumericValue": 504,
      "hasMeasurementUnitLabel": "http://qudt.org/vocab/unit/MegaPA",
      "specifiesValueOf": "ultimate tensile strength"
    }
  },
  "isSpecifiedOutputOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Assay:pmdao-tto-tt-S355-2"
  },
  "source": {
    "type": "Property",
    "value": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/MeasurementDatum/context.jsonld"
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
