<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Material
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A material is a portion of matter that may participate in some manufacturing process and whose shape is not relevant for its participation in the manufacturing process. (PMD Core Ontology 3.1.2 class 'material', https://w3id.org/pmd/co/PMD_0000000. Entity type and attribute names are the PascalCase / camelCase forms of the English rdfs:labels; context.jsonld maps them to the PMDco, BFO, RO, IAO and OBI IRIs.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Material'
- `name[string]`: The name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `pmdClass[array]`: Not a PMDco term (Smart Data Models addition) standing for rdf:type: the PMDco classes this entity is an instance of, given by their English rdfs:label, verbatim. Enum of the 181 non-deprecated classes of the 'material' branch (pmd:PMD_0000000, the root and all subclasses in PMDco 3.1.2, including subclasses that PMDco only states through owl:intersectionOf). Several values are allowed (e.g. a material that is both 'steel' and 'structural material').
- `hasCharacteristic[array]`: PMDco 'has characteristic': Inverse of characteristic_of Flattened: in PMDco the bearer has a characteristic (an instance of a quality/property class), whose value is given by a scalar value specification (has value specification / specifies value of) with a number and a unit. Here each item gives the characteristic class, the number and the unit. Typical uses: intensive material properties such as density, elastic modulus or hardness. Model: [http://purl.obolibrary.org/obo/RO_0000053](http://purl.obolibrary.org/obo/RO_0000053)
- `hasRelationalProperty[array]`: PMDco 'has relational property': a relation between an independent continuant (the bearer) and a relational quality, in which the quality specifically depends on the bearer for its existence Flattened from the PMDco 'chemical composition' pattern: a fraction (e.g. mass fraction) is a relational quality of the material towards a portion of a chemical element that is part of it, and is specified by a fraction value specification. Here each item gives the fraction class, the element portion class, the number and the unit. Model: [https://w3id.org/pmd/co/PMD_0025998](https://w3id.org/pmd/co/PMD_0025998)
- `hasRole[array]`: PMDco 'has role': a relation between an independent continuant (the bearer) and a role, in which the role specifically depends on the bearer for its existence The role classes borne (English rdfs:label), e.g. 'material product role', 'precursor role'. Model: [http://purl.obolibrary.org/obo/RO_0000087](http://purl.obolibrary.org/obo/RO_0000087)
- `isSpecifiedInputOf[array]`: PMDco 'is specified input of': A relation between a completely executed planned process and a continuant participating in that process that is not created during the process. The presence of the continuant during the process is explicitly specified in the plan specification which the process realizes the concretization of. Points to ManufacturingProcess or Assay entities that take this material as specified input. Model: [http://purl.obolibrary.org/obo/OBI_0000295](http://purl.obolibrary.org/obo/OBI_0000295)
- `isSpecifiedOutputOf[array]`: PMDco 'is specified output of': A relation between a completely executed planned process and a continuant participating in that process. The presence of the continuant at the end of the process is explicitly specified in the objective specification which the process realizes the concretization of. Points to ManufacturingProcess entities that produced this material. Model: [http://purl.obolibrary.org/obo/OBI_0000312](http://purl.obolibrary.org/obo/OBI_0000312)
- `isManufacturedBy[uri]`: PMDco 'is_manufactured_by': c is_manufactured_by o means that there was a process p in which c was built in which a person, or set of people or machines did the work(bore the Manufacturer Role, and those people/and or machines were members or of directed by the organization to do this. Points to the manufacturer (e.g. an Organization entity). Model: [http://purl.obolibrary.org/obo/OBI_0000304](http://purl.obolibrary.org/obo/OBI_0000304)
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
Material:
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
      - Material
      description: NGSI-LD Entity type. It must be equal to 'Material'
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
        - 45S5 bioglass
        - S53P4 bioglass
        - alloy
        - alloy steel
        - alumina ceramic
        - aluminium alloy
        - aluminosilicate ceramic
        - aluminosilicate glass
        - aluminosilicate gorilla glass
        - aluminum nitride ceramic
        - amorphous material
        - amorphous metal glass
        - amorphous polyethylene terephthalate
        - atactic polypropylene
        - barium glass
        - barium titanate ceramic
        - beryllia ceramic
        - bio-based chemical
        - bio-based material
        - bioactive ceramic
        - bioactive glass
        - bioceramic
        - biodegradable polymers
        - biogenic mineral
        - bioinert ceramic
        - biological material
        - biomedical material
        - biopolymer
        - bioresorbable ceramic
        - bismuth strontium calcium copper oxide ceramic
        - bisphenol a epoxy
        - borate glass
        - borate-based bioactive glass
        - boride ceramic
        - boron carbide ceramic
        - boron nitride ceramic
        - borosilicate glass
        - carbide ceramic
        - carbon steel
        - cast iron
        - ceramic
        - chalcogenide glass
        - chemically strengthened glass
        - chromium steel
        - clay
        - clay-based ceramic
        - cobalt-borosilicate glass
        - compound semiconductor
        - conductive glass
        - copper alloy
        - crown glass
        - crystalline material
        - crystalline polyethylene terephthalate
        - dielectric ceramic
        - earthenware
        - elastomer
        - electroceramic
        - electrochromic glass
        - elemental semiconductor
        - engineered biopolymer
        - engineered material
        - epoxy resin
        - ethylene propylene diene monomer
        - ferrous metal
        - flexible polyvinyl chloride
        - flint glass
        - fritted ceramic
        - functional glass
        - functional material
        - fused silica glass
        - general purpose polystyrene
        - geogenic mineral
        - germanate glass
        - glass
        - glass-ceramic
        - gold metal
        - high impact polystyrene
        - high-density polyethylene
        - high-temperature resistant glass
        - hybrid semiconductor
        - hydroxyapatite ceramic
        - ion-exchanged glass
        - iron-based metallic glass
        - iron-borosilicate glass
        - isotactic polypropylene
        - kaolinite ceramic
        - laminated glass
        - lead glass
        - lead zirconate titanate ceramic
        - leucite-based glass-ceramic
        - linear low-density polyethylene
        - lithium disilicate glass-ceramic
        - low-density polyethylene
        - magnesia ceramic
        - magnesia-stabilized zirconia ceramic
        - magnesium-based metallic glass
        - magnetic ceramic
        - magnetic glass
        - material
        - melamine formaldehyde
        - metal
        - mineral
        - mullite ceramic
        - natural ceramic
        - natural organic material
        - natural rubber
        - nickel alloy
        - nitride ceramic
        - nitrile butadiene rubber
        - non-clay ceramic
        - non-ferrous metal
        - non-oxide ceramic
        - non-silicate glass
        - nonlinear optical glass
        - novolac epoxy
        - optical glass
        - organic semiconductor
        - oxide ceramic
        - palladium metal
        - phenol-formaldehyde resin
        - phenolic resin
        - phosphate glass
        - phosphate-based bioactive glass
        - photochromic glass
        - platinum metal
        - polybutylene succinate
        - polychloropren
        - polyethylene
        - polyethylene terephthalate
        - polyhydroxyalkanoates
        - polylactic acid
        - polymer
        - polypropylene
        - polystyrene
        - polyvinyl chloride
        - porcelain
        - potash lead glass
        - precious metal
        - pyrex-type glass
        - rhodium metal
        - rigid polyvinyl chloride
        - semiconductor
        - silicate ceramic
        - silicate glass
        - silicate-based bioactive glass
        - silicide ceramic
        - silicon carbide ceramic
        - silicon nitride ceramic
        - silicone rubber
        - silver metal
        - soda-lime glass
        - specialty glass
        - stainless steel
        - steel
        - stoneware
        - structural material
        - styrene-butadiene rubber
        - superconducting ceramic
        - syndiotactic polypropylene
        - synthetic rubber
        - technical ceramic
        - tellurite glass
        - thermochromic glass
        - thermoplastic polymer
        - thermosetting polymer
        - thermosetting polyurethane
        - titania ceramic
        - titanium alloy
        - titanium diboride ceramic
        - tool steel
        - toughened (tempered) glass
        - transparent glass-ceramic
        - tungsten carbide ceramic
        - unsaturated polyester resins
        - urea formaldehyde
        - yttria-stabilized zirconia ceramic
        - yttrium barium copper oxide ceramic
        - zinc alloy
        - zirconia ceramic
        - zirconium diboride ceramic
        - zirconium-based metallic glass
      description: 'Not a PMDco term (Smart Data Models addition) standing for rdf:type: the PMDco classes this entity is an instance of, given by their English rdfs:label, verbatim. Enum of the 181 non-deprecated classes of the ''material'' branch (pmd:PMD_0000000, the root and all subclasses in PMDco 3.1.2, including subclasses that PMDco only states through owl:intersectionOf). Several values are allowed (e.g. a material that is both ''steel'' and ''structural material'').'
      x-ngsi:
        type: Property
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
      description: 'PMDco ''has characteristic'': Inverse of characteristic_of Flattened: in PMDco the bearer has a characteristic (an instance of a quality/property class), whose value is given by a scalar value specification (has value specification / specifies value of) with a number and a unit. Here each item gives the characteristic class, the number and the unit. Typical uses: intensive material properties such as density, elastic modulus or hardness.'
      x-ngsi:
        type: Property
        model: http://purl.obolibrary.org/obo/RO_0000053
    hasRelationalProperty:
      type: array
      items:
        type: object
        properties:
          relationalProperty:
            type: string
            enum:
            - area fraction
            - area number density
            - count per mass
            - count per volume
            - fraction property
            - length fraction
            - length number density
            - mass concentration
            - mass fraction
            - molar fraction
            - volume fraction
            - volume per mass
            description: 'Not a PMDco term: the PMDco fraction class (English rdfs:label) of the relational property, e.g. mass fraction.'
            x-ngsi:
              type: Property
          towards:
            type: string
            enum:
            - portion of aluminium
            - portion of antimony
            - portion of argon
            - portion of arsenic
            - portion of barium
            - portion of beryllium
            - portion of bismuth
            - portion of bohrium
            - portion of boron
            - portion of bromine
            - portion of cadmium
            - portion of caesium
            - portion of calcium
            - portion of carbon
            - portion of cerium
            - portion of chlorine
            - portion of chromium
            - portion of cobalt
            - portion of copper
            - portion of erbium
            - portion of fluorine
            - portion of gallium
            - portion of germanium
            - portion of gold
            - portion of hafnium
            - portion of helium
            - portion of hydrogen
            - portion of indium
            - portion of iodine
            - portion of iridium
            - portion of iron
            - portion of krypton
            - portion of lanthanum
            - portion of lead
            - portion of lithium
            - portion of magnesium
            - portion of manganese
            - portion of mercury
            - portion of molybdenum
            - portion of neodymium
            - portion of neon
            - portion of nickel
            - portion of niobium
            - portion of nitrogen
            - portion of osmium
            - portion of oxygen
            - portion of palladium
            - portion of phosphorus
            - portion of platinum
            - portion of potassium
            - portion of pure chemical element
            - portion of rhenium
            - portion of rhodium
            - portion of ruthenium
            - portion of samarium
            - portion of scandium
            - portion of selenium
            - portion of silicon
            - portion of silver
            - portion of sodium
            - portion of sulfur
            - portion of tantalum
            - portion of tellurium
            - portion of thallium
            - portion of tin
            - portion of titanium
            - portion of tungsten
            - portion of uranium
            - portion of vanadium
            - portion of xenon
            - portion of yttrium
            - portion of zinc
            - portion of zirconium
            description: 'PMDco ''towards'': q towards e2 if and only if q is a relational quality such that q inheres-in some e, and e != e2 and q is dependent on e2 The PMDco class (English rdfs:label) of the portion of pure chemical element that the fraction is about, e.g. portion of iron.'
            x-ngsi:
              type: Property
              model: http://purl.obolibrary.org/obo/RO_0002503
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
        - relationalProperty
        - towards
        - hasSpecifiedNumericValue
      description: 'PMDco ''has relational property'': a relation between an independent continuant (the bearer) and a relational quality, in which the quality specifically depends on the bearer for its existence Flattened from the PMDco ''chemical composition'' pattern: a fraction (e.g. mass fraction) is a relational quality of the material towards a portion of a chemical element that is part of it, and is specified by a fraction value specification. Here each item gives the fraction class, the element portion class, the number and the unit.'
      x-ngsi:
        type: Property
        model: https://w3id.org/pmd/co/PMD_0025998
    hasRole:
      type: array
      items:
        type: string
        enum:
        - evaluant role
        - investigation agent role
        - manufacturer role
        - material product role
        - precursor role
        - role
        - sample role
        - waste role
      description: 'PMDco ''has role'': a relation between an independent continuant (the bearer) and a role, in which the role specifically depends on the bearer for its existence The role classes borne (English rdfs:label), e.g. ''material product role'', ''precursor role''.'
      x-ngsi:
        type: Property
        model: http://purl.obolibrary.org/obo/RO_0000087
    isSpecifiedInputOf:
      type: array
      items:
        type: string
        format: uri
      description: 'PMDco ''is specified input of'': A relation between a completely executed planned process and a continuant participating in that process that is not created during the process. The presence of the continuant during the process is explicitly specified in the plan specification which the process realizes the concretization of. Points to ManufacturingProcess or Assay entities that take this material as specified input.'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/OBI_0000295
    isSpecifiedOutputOf:
      type: array
      items:
        type: string
        format: uri
      description: 'PMDco ''is specified output of'': A relation between a completely executed planned process and a continuant participating in that process. The presence of the continuant at the end of the process is explicitly specified in the objective specification which the process realizes the concretization of. Points to ManufacturingProcess entities that produced this material.'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/OBI_0000312
    isManufacturedBy:
      type: string
      format: uri
      description: 'PMDco ''is_manufactured_by'': c is_manufactured_by o means that there was a process p in which c was built in which a person, or set of people or machines did the work(bore the Manufacturer Role, and those people/and or machines were members or of directed by the organization to do this. Points to the manufacturer (e.g. an Organization entity).'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/OBI_0000304
  type: object
  description: A material is a portion of matter that may participate in some manufacturing process and whose shape is not relevant for its participation in the manufacturing process. (PMD Core Ontology 3.1.2 class 'material', https://w3id.org/pmd/co/PMD_0000000. Entity type and attribute names are the PascalCase / camelCase forms of the English rdfs:labels; context.jsonld maps them to the PMDco, BFO, RO, IAO and OBI IRIs.)
  required:
  - id
  - type
  - pmdClass
  x-version: 0.0.1
  x-model-tags: PMDco,Materials,MaterialsScience,BFO
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/Material/schema.json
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

#### Material NGSI-v2 key-values Example

Here is an example of a Material in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Material:bam-s355-sheet-pmdao-onto-1",
  "type": "Material",
  "name": "S355 (1.0577) structural steel, sheet of the PMD S355 reference dataset",
  "description": "Portion of S355 (material number 1.0577) structural steel, designation according to DIN EN 10025-2:2019, making up the steel sheet from which the tensile test pieces Zx1-Zx4, Zy1-Zy3 and Zd2-Zd3 were taken.",
  "pmdClass": [
    "steel",
    "structural material"
  ],
  "isSpecifiedInputOf": [
    "urn:ngsi-ld:ManufacturingProcess:bam-s355-testpiece-preparation"
  ],
  "source": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
}
```

</details>

#### Material NGSI-v2 normalized Example

Here is an example of a Material in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Material:bam-s355-sheet-pmdao-onto-1",
  "type": "Material",
  "name": {
    "type": "Text",
    "value": "S355 (1.0577) structural steel, sheet of the PMD S355 reference dataset"
  },
  "description": {
    "type": "Text",
    "value": "Portion of S355 (material number 1.0577) structural steel, designation according to DIN EN 10025-2:2019, making up the steel sheet from which the tensile test pieces Zx1-Zx4, Zy1-Zy3 and Zd2-Zd3 were taken."
  },
  "pmdClass": {
    "type": "StructuredValue",
    "value": [
      "steel",
      "structural material"
    ]
  },
  "isSpecifiedInputOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ManufacturingProcess:bam-s355-testpiece-preparation"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
  }
}
```

</details>

#### Material NGSI-LD key-values Example

Here is an example of a Material in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Material:bam-s355-sheet-pmdao-onto-1",
  "type": "Material",
  "name": "S355 (1.0577) structural steel, sheet of the PMD S355 reference dataset",
  "description": "Portion of S355 (material number 1.0577) structural steel, designation according to DIN EN 10025-2:2019, making up the steel sheet from which the tensile test pieces Zx1-Zx4, Zy1-Zy3 and Zd2-Zd3 were taken.",
  "pmdClass": [
    "steel",
    "structural material"
  ],
  "isSpecifiedInputOf": [
    "urn:ngsi-ld:ManufacturingProcess:bam-s355-testpiece-preparation"
  ],
  "source": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/Material/context.jsonld"
  ]
}
```

</details>

#### Material NGSI-LD normalized Example

Here is an example of a Material in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Material:bam-s355-sheet-pmdao-onto-1",
  "type": "Material",
  "name": {
    "type": "Property",
    "value": "S355 (1.0577) structural steel, sheet of the PMD S355 reference dataset"
  },
  "description": {
    "type": "Property",
    "value": "Portion of S355 (material number 1.0577) structural steel, designation according to DIN EN 10025-2:2019, making up the steel sheet from which the tensile test pieces Zx1-Zx4, Zy1-Zy3 and Zd2-Zd3 were taken."
  },
  "pmdClass": {
    "type": "Property",
    "value": [
      "steel",
      "structural material"
    ]
  },
  "isSpecifiedInputOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ManufacturingProcess:bam-s355-testpiece-preparation"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Real data: test piece Zx2 (process pmdao-tto-tt-S355-2) of 'Full dataset of several mechanical tests on an S355 steel sheet as reference data for digital representations', Bundesanstalt fuer Materialforschung und -pruefung (BAM), Zenodo https://doi.org/10.5281/zenodo.6778336, CC-BY-4.0 (also mapped to PMDco in https://github.com/materialdigital/tensile-test-ontology). Classes and relations from PMD Core Ontology 3.1.2, CC-BY-4.0, Plattform MaterialDigital, https://w3id.org/pmd/co"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/pmd-core-ontology/models/Material/context.jsonld"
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
