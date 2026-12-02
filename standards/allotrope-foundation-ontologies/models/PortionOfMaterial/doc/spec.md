<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: PortionOfMaterial
=========================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An independent material continuant that is self-connected and retains its identity over time. [CHMO] (AFO REC/2026/09 class 'portion of material', http://purl.obolibrary.org/obo/CHMO_0000993. The entity type is the PascalCase form of the AFO skos:prefLabel; attribute names are the camelCase form of the prefLabels of the AFO relations and facet classes they stand for.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'PortionOfMaterial'
- `name[string]`: The name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `afoClass[array]`: Not an AFO term (Smart Data Models addition): the AFO classes this entity is an instance of, given by their skos:prefLabel, verbatim. Stands for rdf:type; covers the 57 classes of the AFO REC/2026/09 'portion of material' branch (the root class and all its subclasses, including classes defined by owl:equivalentClass).
- `hasRole[array]`: RO 'has role': A relation between an independent continuant (the bearer) and a role, in which the role specifically depends on the bearer for its existence [RO] Values are the skos:prefLabels, verbatim, of the 179 classes of the AFO REC/2026/09 'role' branch (e.g. 'sample role', 'reference sample role', 'analyte role', 'solvent role'). Flattened: the role individual is replaced by its class label. Model: [http://purl.obolibrary.org/obo/RO_0000087](http://purl.obolibrary.org/obo/RO_0000087)
- `sampleIdentifier[string]`: AFO class 'sample identifier': Sample id is a measurement metadata that identifies a sample being measured. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0001118](http://purl.allotrope.org/ontologies/result#AFR_0001118)
- `batchIdentifier[string]`: AFO class 'batch identifier': A batch identifier is an identifier that identifies a batch. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0001120](http://purl.allotrope.org/ontologies/result#AFR_0001120)
- `lotNumber[string]`: AFO class 'lot number': A lot number is an information content entity which is an identical sequence of character borne by part of manufactured product or its packaging for each instances of a product class in a discrete batch of an item. [IAO] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.obolibrary.org/obo/IAO_0000132](http://purl.obolibrary.org/obo/IAO_0000132)
- `chemicalName[string]`: AFO class 'chemical name': A chemical name is the written name of a chemical substance that shows the names of each of its elements or subcompounds. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0002292](http://purl.allotrope.org/ontologies/result#AFR_0002292)
- `quantifiedBy[array]`: AFO 'quantified by': Relation of something that is quantified by some quantity value which expresses it relative to some other thing. [Allotrope] Flattened: in AFO the bearer is quantified by a quantity value (qudt:QuantityValue, typed with an AFO quantification facet class) that has a numeric value and a unit; here each item gives that class (quantity), numericValue, unit and optionally standardUncertainty. Typical uses: mass, volume, concentration, purity, pH of the sample. Model: [http://purl.allotrope.org/ontologies/property#AFX_0002684](http://purl.allotrope.org/ontologies/property#AFX_0002684)
- `hasIngredient[array]`: AFO 'has ingredient': An ingredient is a material that enters into a compound or is part of any combination or mixture. [Allotrope] Points to other PortionOfMaterial entities (ingredients of a mixture). Model: [http://purl.allotrope.org/ontologies/property#AFX_0000365](http://purl.allotrope.org/ontologies/property#AFX_0000365)
- `containedIn[uri]`: AFO 'contained in': Inverse of contains. [Allotrope] Points to the Device entity (typically afoClass 'container', 'vial', ...) that holds the material. Model: [http://purl.allotrope.org/ontologies/property#AFX_0001049](http://purl.allotrope.org/ontologies/property#AFX_0001049)
- `materialInputOf[array]`: AFO 'material input of': Inverse of 'has material input'. [Allotrope] Points to PlannedProcess entities that take this material as input. Model: [http://purl.allotrope.org/ontologies/property#AFX_0000554](http://purl.allotrope.org/ontologies/property#AFX_0000554)
- `materialOutputOf[array]`: AFO 'material output of': Inverse of 'has material output'. [Allotrope] Points to PlannedProcess entities that produced this material. Model: [http://purl.allotrope.org/ontologies/property#AFX_0002735](http://purl.allotrope.org/ontologies/property#AFX_0002735)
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
PortionOfMaterial:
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
      - PortionOfMaterial
      description: NGSI-LD Entity type. It must be equal to 'PortionOfMaterial'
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
        - acetylene gas
        - air
        - ammonia gas
        - argon gas
        - association colloid
        - bubble
        - carbon dioxide gas
        - carbon monoxide gas
        - chemical mixture
        - chemical substance
        - colloid
        - dispersion colloid
        - emulsion
        - ethene gas
        - fluid
        - foam
        - gas
        - gas in liquid solution
        - gas in solid solution
        - gas mixture
        - gel
        - helium gas
        - heterogeneous mixture
        - homogeneous mixture
        - hydrogen gas
        - liquid
        - liquid aerosol
        - liquid in liquid solution
        - liquid in solid solution
        - liquid nitrogen
        - methane gas
        - molecular colloid
        - nitrogen gas
        - oxygen gas
        - ozone gas
        - plasma
        - portion of bulk stuff
        - portion of compound
        - portion of element
        - portion of material
        - portion of mixed material
        - portion of pure substance
        - portion of salt
        - portion of silver nitrate
        - portion of water
        - sol
        - solid
        - solid aerosol
        - solid foam
        - solid heterogeneous mixture
        - solid in liquid solution
        - solid in solid solution
        - solid sol
        - solution
        - spray
        - supercritical fluid
        - suspension
      description: 'Not an AFO term (Smart Data Models addition): the AFO classes this entity is an instance of, given by their skos:prefLabel, verbatim. Stands for rdf:type; covers the 57 classes of the AFO REC/2026/09 ''portion of material'' branch (the root class and all its subclasses, including classes defined by owl:equivalentClass).'
      x-ngsi:
        type: Property
    hasRole:
      type: array
      uniqueItems: true
      items:
        type: string
        enum:
        - abraded material role
        - abrading material role
        - abrading role
        - abrading source role
        - active pharmaceutical ingredient role
        - additive role
        - analysis role
        - analyst role
        - analyte role
        - approver
        - approving role
        - batch role
        - blank role
        - buffer solution role
        - by-product role
        - calibrated instrument role
        - calibration item role
        - calibration role
        - calibration sample role
        - carrier role
        - carrying role
        - catalyst role
        - cleaning agent role
        - cleaning role
        - coated material role
        - coating process role
        - coating role
        - component role
        - continuous phase role
        - control sample role
        - controlled object role
        - controller role
        - controlling role
        - coolant role
        - cooling role
        - debris role
        - degradation product role
        - destination role
        - detection role
        - detection stimulant role
        - detection target role
        - detector role
        - detergent role
        - diluent role
        - diluted material role
        - dilution role
        - dispensed material role
        - dispensing role
        - dispersant role
        - dispersed phase role
        - dispersion role
        - dissolution role
        - drying additive role
        - drying medium role
        - drying role
        - enantiomeric impurity role
        - excipient role
        - experiment sample role
        - extraneous contaminant role
        - filtrate role
        - filtration role
        - formulation role
        - fraction role
        - fuel role
        - head
        - heterozygous control sample role
        - homozygous control sample role
        - identified degradation product role
        - identified impurity role
        - impurity role
        - in-port role
        - ingredient role
        - initial response
        - internal standard role
        - internal standard sample role
        - investigator
        - ion role
        - limiting reagent role
        - linking medium role
        - linking role
        - loaded material
        - loading medium role
        - loading role
        - localization role
        - make-up role
        - manufacturer role
        - marker role
        - material cleaned role
        - material dried role
        - material input role
        - material output role
        - material supplier role
        - matrix role
        - matrix sample role
        - measurand role
        - measurement role
        - nebulizer support role
        - negative control sample role
        - non-specific DNA amplification control sample role
        - operand role
        - operator role
        - origin role
        - out-port role
        - oxidant role
        - particulate phase
        - physical input role
        - physical output role
        - physical product role
        - physical signal role
        - population role
        - port role
        - positive control sample role
        - post
        - potential impurity role
        - primary response
        - product role
        - purge gas role
        - quality control sample role
        - reactant role
        - reaction intermediate role
        - reaction mixture role
        - reagent role
        - received object role
        - receiver role
        - receptor role
        - reference DNA control sample role
        - reference material role
        - reference role
        - reference sample role
        - reference signal
        - researcher
        - retentate role
        - reviewer
        - rinse solution role
        - role
        - sample introduction medium role
        - sample role
        - sample role (preparation)
        - sample set role
        - sampling role
        - selected device
        - selected object role
        - selection role
        - selection target role
        - sender role
        - sent object role
        - signed object
        - signer
        - signing role
        - solute role
        - solvent role
        - specification target role
        - specified degradation product role
        - specified impurity role
        - specimen role
        - spiked sample role
        - standard material role
        - standard sample role
        - starting material role
        - storage medium role
        - storage role
        - stored object role
        - subject role
        - submission role
        - submitter role
        - subsystem role
        - support role
        - synthesis role
        - system bond role
        - system role
        - titrant role
        - transfer medium role
        - transferred material
        - transferring role
        - unidentified impurity role
        - unknown sample role
        - unspecified impurity role
        - unspiked sample role
        - validation sample role
      description: 'RO ''has role'': A relation between an independent continuant (the bearer) and a role, in which the role specifically depends on the bearer for its existence [RO] Values are the skos:prefLabels, verbatim, of the 179 classes of the AFO REC/2026/09 ''role'' branch (e.g. ''sample role'', ''reference sample role'', ''analyte role'', ''solvent role''). Flattened: the role individual is replaced by its class label.'
      x-ngsi:
        type: Property
        model: http://purl.obolibrary.org/obo/RO_0000087
    sampleIdentifier:
      type: string
      description: 'AFO class ''sample identifier'': Sample id is a measurement metadata that identifies a sample being measured. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0001118
    batchIdentifier:
      type: string
      description: 'AFO class ''batch identifier'': A batch identifier is an identifier that identifies a batch. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0001120
    lotNumber:
      type: string
      description: 'AFO class ''lot number'': A lot number is an information content entity which is an identical sequence of character borne by part of manufactured product or its packaging for each instances of a product class in a discrete batch of an item. [IAO] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.obolibrary.org/obo/IAO_0000132
    chemicalName:
      type: string
      description: 'AFO class ''chemical name'': A chemical name is the written name of a chemical substance that shows the names of each of its elements or subcompounds. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0002292
    quantifiedBy:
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
      description: 'AFO ''quantified by'': Relation of something that is quantified by some quantity value which expresses it relative to some other thing. [Allotrope] Flattened: in AFO the bearer is quantified by a quantity value (qudt:QuantityValue, typed with an AFO quantification facet class) that has a numeric value and a unit; here each item gives that class (quantity), numericValue, unit and optionally standardUncertainty. Typical uses: mass, volume, concentration, purity, pH of the sample.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/property#AFX_0002684
    hasIngredient:
      type: array
      items:
        type: string
        format: uri
      description: 'AFO ''has ingredient'': An ingredient is a material that enters into a compound or is part of any combination or mixture. [Allotrope] Points to other PortionOfMaterial entities (ingredients of a mixture).'
      x-ngsi:
        type: Relationship
        model: http://purl.allotrope.org/ontologies/property#AFX_0000365
    containedIn:
      type: string
      format: uri
      description: 'AFO ''contained in'': Inverse of contains. [Allotrope] Points to the Device entity (typically afoClass ''container'', ''vial'', ...) that holds the material.'
      x-ngsi:
        type: Relationship
        model: http://purl.allotrope.org/ontologies/property#AFX_0001049
    materialInputOf:
      type: array
      items:
        type: string
        format: uri
      description: 'AFO ''material input of'': Inverse of ''has material input''. [Allotrope] Points to PlannedProcess entities that take this material as input.'
      x-ngsi:
        type: Relationship
        model: http://purl.allotrope.org/ontologies/property#AFX_0000554
    materialOutputOf:
      type: array
      items:
        type: string
        format: uri
      description: 'AFO ''material output of'': Inverse of ''has material output''. [Allotrope] Points to PlannedProcess entities that produced this material.'
      x-ngsi:
        type: Relationship
        model: http://purl.allotrope.org/ontologies/property#AFX_0002735
  type: object
  description: An independent material continuant that is self-connected and retains its identity over time. [CHMO] (AFO REC/2026/09 class 'portion of material', http://purl.obolibrary.org/obo/CHMO_0000993. The entity type is the PascalCase form of the AFO skos:prefLabel; attribute names are the camelCase form of the prefLabels of the AFO relations and facet classes they stand for.)
  required:
  - id
  - type
  - afoClass
  x-version: 0.0.1
  x-model-tags: AFO,Allotrope,Laboratory,Sample,Material,Chemistry
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/PortionOfMaterial/schema.json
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

#### PortionOfMaterial NGSI-v2 key-values Example

Here is an example of a PortionOfMaterial in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PortionOfMaterial:smp-2026-0457-a",
  "type": "PortionOfMaterial",
  "name": "Acetaminophen 500 mg tablets, test solution A",
  "description": "Test solution prepared from 20 powdered tablets, diluted in mobile phase for the HPLC assay.",
  "afoClass": [
    "solution"
  ],
  "hasRole": [
    "sample role"
  ],
  "sampleIdentifier": "SMP-2026-0457-A",
  "batchIdentifier": "EXB-24117",
  "chemicalName": "N-(4-hydroxyphenyl)acetamide",
  "quantifiedBy": [
    {
      "quantity": "sample weight",
      "numericValue": 55.4,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Milligram"
    },
    {
      "quantity": "volume",
      "numericValue": 500,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Milliliter"
    },
    {
      "quantity": "mass concentration",
      "numericValue": 0.1,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#MilligramPerMilliliter"
    }
  ],
  "materialInputOf": [
    "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01"
  ],
  "source": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/",
  "dateCreated": "2026-11-12T08:40:00Z"
}
```

</details>

#### PortionOfMaterial NGSI-v2 normalized Example

Here is an example of a PortionOfMaterial in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PortionOfMaterial:smp-2026-0457-a",
  "type": "PortionOfMaterial",
  "name": {
    "type": "Text",
    "value": "Acetaminophen 500 mg tablets, test solution A"
  },
  "description": {
    "type": "Text",
    "value": "Test solution prepared from 20 powdered tablets, diluted in mobile phase for the HPLC assay."
  },
  "afoClass": {
    "type": "StructuredValue",
    "value": [
      "solution"
    ]
  },
  "hasRole": {
    "type": "StructuredValue",
    "value": [
      "sample role"
    ]
  },
  "sampleIdentifier": {
    "type": "Text",
    "value": "SMP-2026-0457-A"
  },
  "batchIdentifier": {
    "type": "Text",
    "value": "EXB-24117"
  },
  "chemicalName": {
    "type": "Text",
    "value": "N-(4-hydroxyphenyl)acetamide"
  },
  "quantifiedBy": {
    "type": "StructuredValue",
    "value": [
      {
        "quantity": "sample weight",
        "numericValue": 55.4,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Milligram"
      },
      {
        "quantity": "volume",
        "numericValue": 500,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Milliliter"
      },
      {
        "quantity": "mass concentration",
        "numericValue": 0.1,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#MilligramPerMilliliter"
      }
    ]
  },
  "materialInputOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/"
  },
  "dateCreated": {
    "type": "DateTime",
    "value": "2026-11-12T08:40:00Z"
  }
}
```

</details>

#### PortionOfMaterial NGSI-LD key-values Example

Here is an example of a PortionOfMaterial in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PortionOfMaterial:smp-2026-0457-a",
  "type": "PortionOfMaterial",
  "name": "Acetaminophen 500 mg tablets, test solution A",
  "description": "Test solution prepared from 20 powdered tablets, diluted in mobile phase for the HPLC assay.",
  "afoClass": [
    "solution"
  ],
  "hasRole": [
    "sample role"
  ],
  "sampleIdentifier": "SMP-2026-0457-A",
  "batchIdentifier": "EXB-24117",
  "chemicalName": "N-(4-hydroxyphenyl)acetamide",
  "quantifiedBy": [
    {
      "quantity": "sample weight",
      "numericValue": 55.4,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Milligram"
    },
    {
      "quantity": "volume",
      "numericValue": 500,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Milliliter"
    },
    {
      "quantity": "mass concentration",
      "numericValue": 0.1,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#MilligramPerMilliliter"
    }
  ],
  "materialInputOf": [
    "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01"
  ],
  "source": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/",
  "dateCreated": "2026-11-12T08:40:00Z",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/PortionOfMaterial/context.jsonld"
  ]
}
```

</details>

#### PortionOfMaterial NGSI-LD normalized Example

Here is an example of a PortionOfMaterial in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:PortionOfMaterial:smp-2026-0457-a",
  "type": "PortionOfMaterial",
  "name": {
    "type": "Property",
    "value": "Acetaminophen 500 mg tablets, test solution A"
  },
  "description": {
    "type": "Property",
    "value": "Test solution prepared from 20 powdered tablets, diluted in mobile phase for the HPLC assay."
  },
  "afoClass": {
    "type": "Property",
    "value": [
      "solution"
    ]
  },
  "hasRole": {
    "type": "Property",
    "value": [
      "sample role"
    ]
  },
  "sampleIdentifier": {
    "type": "Property",
    "value": "SMP-2026-0457-A"
  },
  "batchIdentifier": {
    "type": "Property",
    "value": "EXB-24117"
  },
  "chemicalName": {
    "type": "Property",
    "value": "N-(4-hydroxyphenyl)acetamide"
  },
  "quantifiedBy": {
    "type": "Property",
    "value": [
      {
        "quantity": "sample weight",
        "numericValue": 55.4,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Milligram"
      },
      {
        "quantity": "volume",
        "numericValue": 500,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Milliliter"
      },
      {
        "quantity": "mass concentration",
        "numericValue": 0.1,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#MilligramPerMilliliter"
      }
    ]
  },
  "materialInputOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/"
  },
  "dateCreated": {
    "type": "Property",
    "value": "2026-11-12T08:40:00Z"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/PortionOfMaterial/context.jsonld"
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
