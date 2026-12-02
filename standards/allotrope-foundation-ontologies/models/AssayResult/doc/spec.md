<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: AssayResult
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The AFO definition of 'assay result' is derived from IUPAC terminology (dct:license iupac-license, 'Reproduced by permission of IUPAC') and is not reproduced here; see the source IRI. (AFO REC/2026/09 class 'assay result', http://purl.allotrope.org/ontologies/result#AFR_0000207. The entity type is the PascalCase form of the AFO skos:prefLabel; attribute names are the camelCase form of the prefLabels of the AFO relations and facet classes they stand for.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'AssayResult'
- `name[string]`: The name of this item. Model: [https://schema.org/name](https://schema.org/name)
- `description[string]`: A description of this item. Model: [https://schema.org/description](https://schema.org/description)
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `afoClass[array]`: Not an AFO term (Smart Data Models addition): the AFO classes this entity is an instance of, given by their skos:prefLabel, verbatim. Stands for rdf:type; covers the 24 classes of the AFO REC/2026/09 'assay result' branch (the root class and all its subclasses, including classes defined by owl:equivalentClass).
- `assayDataIdentifier[string]`: AFO class 'assay data identifier': An assay data identifier is an identifier that identifies some assay data. Assay data is a description of an assay containing parameters and results of the assay and metadata about the assay. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0002019](http://purl.allotrope.org/ontologies/result#AFR_0002019)
- `measurementTime[date-time]`: AFO class 'measurement time': The date/time of the measurement. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON. Model: [http://purl.allotrope.org/ontologies/result#AFR_0000952](http://purl.allotrope.org/ontologies/result#AFR_0000952)
- `hasFacet[array]`: AFO 'has facet': Relation between an information content entity and some part of it called a facet that is covers some general aspect of information context. [Allotrope] Flattened: in AFO the bearer is quantified by a quantity value (qudt:QuantityValue, typed with an AFO quantification facet class) that has a numeric value and a unit; here each item gives that class (quantity), numericValue, unit and optionally standardUncertainty. Holds the reported quantity values of the result. Model: [http://purl.allotrope.org/ontologies/property#AFX_0002803](http://purl.allotrope.org/ontologies/property#AFX_0002803)
- `dataOutputOf[uri]`: AFO 'data output of': Inverse of 'has data output'. [Allotrope] Points to the PlannedProcess entity that produced this result. Model: [http://purl.allotrope.org/ontologies/property#AFX_0002734](http://purl.allotrope.org/ontologies/property#AFX_0002734)
- `isAbout[array]`: AFO 'is about': (No skos:definition in AFO; skos:example: This document is about information artifacts and their representations. [IAO]) Points to the PortionOfMaterial entities (samples) the result is about. Model: [http://purl.obolibrary.org/obo/IAO_0000136](http://purl.obolibrary.org/obo/IAO_0000136)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `afoClass`
- `hasFacet`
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
AssayResult:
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
      - AssayResult
      description: NGSI-LD Entity type. It must be equal to 'AssayResult'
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
        - analysis assay result
        - assay result
        - bulk density
        - calibration curve
        - capillary electrophoresis result
        - chemical map
        - chromatogram
        - chromatography result
        - code scan result
        - dissolved amount
        - distribution
        - fingerprint
        - microplate reader measurement result
        - nuclear magnetic resonance result
        - nuclear magnetic resonance spectroscopy result
        - nuclear magnetic resonance spectrum
        - overlay of scans
        - particle sizing result
        - standard measured value
        - temperature measurement result
        - titration curve
        - titration result
        - trend
        - weighing result
      description: 'Not an AFO term (Smart Data Models addition): the AFO classes this entity is an instance of, given by their skos:prefLabel, verbatim. Stands for rdf:type; covers the 24 classes of the AFO REC/2026/09 ''assay result'' branch (the root class and all its subclasses, including classes defined by owl:equivalentClass).'
      x-ngsi:
        type: Property
    assayDataIdentifier:
      type: string
      description: 'AFO class ''assay data identifier'': An assay data identifier is an identifier that identifies some assay data. Assay data is a description of an assay containing parameters and results of the assay and metadata about the assay. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0002019
    measurementTime:
      type: string
      description: 'AFO class ''measurement time'': The date/time of the measurement. [Allotrope] Flattened: the AFO facet individual is replaced by its literal value, as in the Allotrope Simple Model (ASM) JSON.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/result#AFR_0000952
      format: date-time
    hasFacet:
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
      description: 'AFO ''has facet'': Relation between an information content entity and some part of it called a facet that is covers some general aspect of information context. [Allotrope] Flattened: in AFO the bearer is quantified by a quantity value (qudt:QuantityValue, typed with an AFO quantification facet class) that has a numeric value and a unit; here each item gives that class (quantity), numericValue, unit and optionally standardUncertainty. Holds the reported quantity values of the result.'
      x-ngsi:
        type: Property
        model: http://purl.allotrope.org/ontologies/property#AFX_0002803
    dataOutputOf:
      type: string
      format: uri
      description: 'AFO ''data output of'': Inverse of ''has data output''. [Allotrope] Points to the PlannedProcess entity that produced this result.'
      x-ngsi:
        type: Relationship
        model: http://purl.allotrope.org/ontologies/property#AFX_0002734
    isAbout:
      type: array
      items:
        type: string
        format: uri
      description: 'AFO ''is about'': (No skos:definition in AFO; skos:example: This document is about information artifacts and their representations. [IAO]) Points to the PortionOfMaterial entities (samples) the result is about.'
      x-ngsi:
        type: Relationship
        model: http://purl.obolibrary.org/obo/IAO_0000136
  type: object
  description: The AFO definition of 'assay result' is derived from IUPAC terminology (dct:license iupac-license, 'Reproduced by permission of IUPAC') and is not reproduced here; see the source IRI. (AFO REC/2026/09 class 'assay result', http://purl.allotrope.org/ontologies/result#AFR_0000207. The entity type is the PascalCase form of the AFO skos:prefLabel; attribute names are the camelCase form of the prefLabels of the AFO relations and facet classes they stand for.)
  required:
  - id
  - type
  - afoClass
  - hasFacet
  x-version: 0.0.1
  x-model-tags: AFO,Allotrope,Laboratory,Assay,Result,Measurement
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/AssayResult/schema.json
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

#### AssayResult NGSI-v2 key-values Example

Here is an example of a AssayResult in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AssayResult:ad-2026-1112-0457-01",
  "type": "AssayResult",
  "name": "Acetaminophen content, SMP-2026-0457-A, injection 1",
  "afoClass": [
    "chromatography result"
  ],
  "assayDataIdentifier": "AD-2026-1112-0457-01",
  "measurementTime": "2026-11-12T09:23:00Z",
  "hasFacet": [
    {
      "quantity": "mass concentration",
      "numericValue": 0.0998,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#MilligramPerMilliliter",
      "standardUncertainty": 0.0006
    },
    {
      "quantity": "pharmaceutical strength",
      "numericValue": 499,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Milligram"
    }
  ],
  "dataOutputOf": "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01",
  "isAbout": [
    "urn:ngsi-ld:PortionOfMaterial:smp-2026-0457-a"
  ],
  "source": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/"
}
```

</details>

#### AssayResult NGSI-v2 normalized Example

Here is an example of a AssayResult in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AssayResult:ad-2026-1112-0457-01",
  "type": "AssayResult",
  "name": {
    "type": "Text",
    "value": "Acetaminophen content, SMP-2026-0457-A, injection 1"
  },
  "afoClass": {
    "type": "StructuredValue",
    "value": [
      "chromatography result"
    ]
  },
  "assayDataIdentifier": {
    "type": "Text",
    "value": "AD-2026-1112-0457-01"
  },
  "measurementTime": {
    "type": "DateTime",
    "value": "2026-11-12T09:23:00Z"
  },
  "hasFacet": {
    "type": "StructuredValue",
    "value": [
      {
        "quantity": "mass concentration",
        "numericValue": 0.0998,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#MilligramPerMilliliter",
        "standardUncertainty": 0.0006
      },
      {
        "quantity": "pharmaceutical strength",
        "numericValue": 499,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Milligram"
      }
    ]
  },
  "dataOutputOf": {
    "type": "URL",
    "value": "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01"
  },
  "isAbout": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:PortionOfMaterial:smp-2026-0457-a"
    ]
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/"
  }
}
```

</details>

#### AssayResult NGSI-LD key-values Example

Here is an example of a AssayResult in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AssayResult:ad-2026-1112-0457-01",
  "type": "AssayResult",
  "name": "Acetaminophen content, SMP-2026-0457-A, injection 1",
  "afoClass": [
    "chromatography result"
  ],
  "assayDataIdentifier": "AD-2026-1112-0457-01",
  "measurementTime": "2026-11-12T09:23:00Z",
  "hasFacet": [
    {
      "quantity": "mass concentration",
      "numericValue": 0.0998,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#MilligramPerMilliliter",
      "standardUncertainty": 0.0006
    },
    {
      "quantity": "pharmaceutical strength",
      "numericValue": 499,
      "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Milligram"
    }
  ],
  "dataOutputOf": "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01",
  "isAbout": [
    "urn:ngsi-ld:PortionOfMaterial:smp-2026-0457-a"
  ],
  "source": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/AssayResult/context.jsonld"
  ]
}
```

</details>

#### AssayResult NGSI-LD normalized Example

Here is an example of a AssayResult in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:AssayResult:ad-2026-1112-0457-01",
  "type": "AssayResult",
  "name": {
    "type": "Property",
    "value": "Acetaminophen content, SMP-2026-0457-A, injection 1"
  },
  "afoClass": {
    "type": "Property",
    "value": [
      "chromatography result"
    ]
  },
  "assayDataIdentifier": {
    "type": "Property",
    "value": "AD-2026-1112-0457-01"
  },
  "measurementTime": {
    "type": "Property",
    "value": "2026-11-12T09:23:00Z"
  },
  "hasFacet": {
    "type": "Property",
    "value": [
      {
        "quantity": "mass concentration",
        "numericValue": 0.0998,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#MilligramPerMilliliter",
        "standardUncertainty": 0.0006
      },
      {
        "quantity": "pharmaceutical strength",
        "numericValue": 499,
        "unit": "http://purl.allotrope.org/ontology/qudt-ext/unit#Milligram"
      }
    ]
  },
  "dataOutputOf": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:PlannedProcess:meas-2026-1112-0457-01"
  },
  "isAbout": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:PortionOfMaterial:smp-2026-0457-a"
    ]
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example (not real laboratory data; AFO has no instance data). Classes, relations, quantities and units from the Allotrope Foundation Ontologies REC/2026/09, CC-BY-4.0, Copyright 2015-2026 Allotrope Foundation, https://purl.allotrope.org/"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/allotrope-foundation-ontologies/models/AssayResult/context.jsonld"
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
