<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: ChemicalStructureIdentifier
===================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/MIT.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **The InChI (IUPAC International Chemical Identifier) of one chemical structure: the InChI string, its InChIKey, the optional AuxInfo line, the InChI layers parsed out of the string (formula, connections, H atoms, charge, protons, stereo, isotopic, fixed-H, reconnected, polymer) and the options used to generate it. InChI is an identifier and a layered string format, not a data model: this entity is a Smart Data Models record of that identifier (InChI Technical Manual and User Guide, InChI Software v1.07.5).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:ChemicalStructureIdentifier:&lt;InChIKey&gt;.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'ChemicalStructureIdentifier'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `InChI[string]`: The InChI string: the IUPAC International Chemical Identifier of the structure, a series of characters derived by applying a set of rules to a chemical structure, made of the version prefix followed by '/'-separated layers in a strictly defined order (TechMan III.a-e). 'InChI=1S/' marks a standard InChI, 'InChI=1/' a non-standard one, 'InChI=1B/' one produced with experimental features (polymers, large molecules). Model: [http://semanticscience.org/resource/CHEMINF_000113](http://semanticscience.org/resource/CHEMINF_000113)
- `InChIKey[string]`: The InChIKey: fixed-length (27 characters) hashed representation of the InChI string, AAAAAAAAAAAAAA-BBBBBBBBFV-P, made of a 14-character hash of the main (mobile-H) layer, an 8-character hash of the remaining layers, the standard/non-standard flag, the version character and the protonation indicator (TechMan V.b). Truncated SHA-256, base-26 encoded. Model: [http://semanticscience.org/resource/CHEMINF_000059](http://semanticscience.org/resource/CHEMINF_000059)
- `AuxInfo[string]`: Auxiliary Information line that may accompany the Identifier (TechMan III.e, Figure 2a): mapping of canonical numbers on original atom numbers (/N:), constitutional equivalence of atoms and mobile-H groups (/E:, /gE:), stereo of the inverted structure (/it:, /iN:), isotopic and fixed-H counterparts (/I:, /F:) and reversibility information (/CRV:, /rA:, /rB:, /rC:). It depends on the input atom order, so it is not an identifier. Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=15&term=AuxInfo](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=15&term=AuxInfo)
- `version[string]`: {InChI version}: the Identifier version number that follows 'InChI=' (always a whole number; the current version of the Identifier is 1). Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=14&term=version](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=14&term=version)
- `identifierKind[string]`: Kind of Identifier given by the character after the version number: 'S' = standard InChI (fixed options; tautomer-invariant connectivity, absolute or no stereo, no bonds to metal), none = non-standard InChI (produced with creation options such as FixedH, RecMet, SUU, SRel), 'B' = experimental features (polymers, more than 1024 atoms). Smart Data Models name for the standard / non-standard distinction of TechMan III.f. Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=15&term=identifierKind](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=15&term=identifierKind)
- `formula[string]`: Main layer, chemical formula sublayer /{formula}: the Hill-sorted elemental formula; for several components, the formulas of the components sorted and separated by dots, with multipliers for identical components (e.g. 2H2O). Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=11&term=formula](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=11&term=formula)
- `connections[string]`: Main layer, connections sublayer /c{connections}: the bonds between the atoms other than those to non-bridging H atoms, as canonical atom numbers; components separated by ';'. Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=11&term=connections](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=11&term=connections)
- `H_atoms[string]`: Main layer, hydrogen sublayer /h{H_atoms}: the immobile (fixed) H atoms and, in parentheses, the groups of atoms sharing mobile H atoms (tautomerism). Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=11&term=H_atoms](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=11&term=H_atoms)
- `charge[string]`: Charge layer, component charge /q{charge}: net charge of each component (surplus of protons over electrons); independent of the other layers. Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=11&term=charge](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=11&term=charge)
- `protons[string]`: Charge layer, protons /p{protons}: number of protons removed from (-) or added to (+) the substance so that a component may be represented without regard to its degree of protonation. Not hashed in the InChIKey: it gives the protonation indicator. Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=12&term=protons](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=12&term=protons)
- `polymer[string]`: Experimental polymer layer /z (InChI Software v1.05+, 'InChI=1B/'): describes polymer structural repeating units; built 'above' the other layers without changing them (TechMan III.d.6 and IV.f). Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=58&term=polymer](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=58&term=polymer)
- `stereo[object]`: Stereochemical layer of the main layer: /b, /t, /m, /s segments (TechMan III.d.3). Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=12&term=stereo](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=12&term=stereo)
  - `dbond[string]`: Segment /b{stereo:dbond}: double bond (sp2, Z/E) stereo parities.
  - `sp3[string]`: Segment /t{stereo:sp3}: tetrahedral (sp3) stereo parities; '?' marks undefined or unknown, 'u' unknown with option SLUUD.
  - `sp3_inverted[string]`: Segment /m{stereo:sp3:inverted}: 0 if the actual structure is the one with the given /t parities, 1 if it is the inverted one ('.' for a component without sp3 stereo).
  - `type[string]`: Segment /s{stereo:type}: 1 = absolute, 2 = relative, 3 = racemic stereo.
- `isotopic[object]`: Isotopic layer (MI) /i: isotopically labelled atoms (/i{isotopic:atoms}), exchangeable isotopic H (/h{isotopic:exchangeable_H}, e.g. D, T) and the stereo changes caused by isotopes. Segments identical to the non-isotopic ones are omitted (TechMan Appendix 2). Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=13&term=isotopic](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=13&term=isotopic)
  - `atoms[string]`: Segment /i{isotopic:atoms}: canonical atom number with mass shift or isotopic H (e.g. 1D3).
  - `exchangeable_H[string]`: Segment /h{isotopic:exchangeable_H}: exchangeable isotopic hydrogen atoms.
  - `stereo[object]`: Stereochemical layer (TechMan III.d.3 and Figure 2): /b double bond (sp2, Z/E) stereo, /t tetrahedral (sp3) stereo and allenes, /m inversion flag of sp3 stereo, /s stereo type. Values are the segment contents without the '/letter' prefix.
- `fixed_H[object]`: Fixed-H layer (F) /f, non-standard InChI only (option FixedH): binds the potentially mobile H atoms to the atoms of the input structure (tautomers distinguished), with its own formula, fixed H, charge, stereo and isotopic (FI) segments and the transposition /o of components. Earlier layers are not affected. Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=14&term=fixed_H](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=14&term=fixed_H)
  - `formula[string]`: Segment /f{fixed_H:formula} (empty = same as the main formula).
  - `H_fixed[string]`: Segment /h{fixed_H:H_fixed}: locations of the fixed H atoms.
  - `charge[string]`: Segment /q{fixed_H:charge}.
  - `stereo[object]`: Stereochemical layer (TechMan III.d.3 and Figure 2): /b double bond (sp2, Z/E) stereo, /t tetrahedral (sp3) stereo and allenes, /m inversion flag of sp3 stereo, /s stereo type. Values are the segment contents without the '/letter' prefix.
  - `isotopic[object]`: Fixed-H isotopic part (FI): /i{fixed_H:isotopic:atoms} and its stereo.
  - `transposition[string]`: Segment /o{transposition}: order of components in the fixed-H layer when it differs from the main layer.
- `reconnected[string]`: Reconnected layer /r (non-standard InChI only, option RecMet): the complete Identifier of the structure with the bonds to metal atoms restored, kept as the '/r...' string (TechMan Appendix 3). Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=93&term=reconnected](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=93&term=reconnected)
- `InChIKeyFirstBlock[string]`: First block of the InChIKey: 14-character hash of the basic (mobile-H) InChI layer; it encodes the molecular skeleton (connectivity) and is the same for all stereoisomers, isotopologues and protonation states of a skeleton. Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=70&term=InChIKeyFirstBlock](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=70&term=InChIKeyFirstBlock)
- `InChIKeySecondBlock[string]`: Second block of the InChIKey: 8-character hash of the remaining layers except /p (stereochemistry and isotopic substitution; in a non-standard InChIKey also fixed tautomeric H). Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=70&term=InChIKeySecondBlock](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=70&term=InChIKeySecondBlock)
- `InChIKeyFlag[string]`: Flag character of the InChIKey: 'S' standard InChIKey (from a standard InChI), 'N' non-standard. Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=71&term=InChIKeyFlag](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=71&term=InChIKeyFlag)
- `InChIKeyVersion[string]`: Version character of the InChIKey: 'A' for InChI version 1, 'B' for version 2, etc. Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=71&term=InChIKeyVersion](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=71&term=InChIKeyVersion)
- `InChIKeyProtonation[string]`: Protonation indicator, last character of the InChIKey: N = neutral (0 protons), M/L/K... = -1/-2/-3..., O/P/Q... = +1/+2/+3..., up to B = -12 and Z = +12; A = fewer than -12 or more than +12. Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=71&term=InChIKeyProtonation](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=71&term=InChIKeyProtonation)
- `options[array]`: InChI Software options used to produce the Identifier (User Guide, Tables 1-4, without the '-' or '/' prefix). Structure perception options (SNon, NEWPSOFF, DoNotAddH, LooseTSACheck) keep a standard InChI; stereo interpretation (SRel, SRac, SUCF), creation (SUU, SLUUD, RecMet, FixedH) and experimental options produce a non-standard or beta InChI. Empty or absent = defaults (standard InChI). Output and I/O options are not listed. Model: [https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/UserGuide/InChI_UserGuide.md#inchi-software-options](https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/UserGuide/InChI_UserGuide.md#inchi-software-options)
- `softwareVersion[string]`: Version of the InChI Software (library or executable) that produced the Identifier, e.g. 1.07.5. Smart Data Models addition for provenance: the Identifier itself only carries the Identifier version (1). Model: [https://github.com/IUPAC-InChI/InChI/releases](https://github.com/IUPAC-InChI/InChI/releases)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `InChI`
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
ChemicalStructureIdentifier:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:ChemicalStructureIdentifier:<InChIKey>.'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - ChemicalStructureIdentifier
      description: NGSI-LD Entity type. It must be equal to 'ChemicalStructureIdentifier'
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
    InChI:
      type: string
      pattern: ^InChI=1[SB]?/
      description: 'The InChI string: the IUPAC International Chemical Identifier of the structure, a series of characters derived by applying a set of rules to a chemical structure, made of the version prefix followed by ''/''-separated layers in a strictly defined order (TechMan III.a-e). ''InChI=1S/'' marks a standard InChI, ''InChI=1/'' a non-standard one, ''InChI=1B/'' one produced with experimental features (polymers, large molecules).'
      x-ngsi:
        type: Property
        model: http://semanticscience.org/resource/CHEMINF_000113
      examples:
      - InChI=1S/C8H10N4O2/c1-10-4-9-6-5(10)7(13)12(3)8(14)11(6)2/h4H,1-3H3
    InChIKey:
      type: string
      pattern: ^[A-Z]{14}-[A-Z]{8}[SN][A-Z]-[A-Z]$
      description: 'The InChIKey: fixed-length (27 characters) hashed representation of the InChI string, AAAAAAAAAAAAAA-BBBBBBBBFV-P, made of a 14-character hash of the main (mobile-H) layer, an 8-character hash of the remaining layers, the standard/non-standard flag, the version character and the protonation indicator (TechMan V.b). Truncated SHA-256, base-26 encoded.'
      x-ngsi:
        type: Property
        model: http://semanticscience.org/resource/CHEMINF_000059
      examples:
      - RYYVLZVUVIJVGH-UHFFFAOYSA-N
    AuxInfo:
      type: string
      pattern: ^AuxInfo=
      description: 'Auxiliary Information line that may accompany the Identifier (TechMan III.e, Figure 2a): mapping of canonical numbers on original atom numbers (/N:), constitutional equivalence of atoms and mobile-H groups (/E:, /gE:), stereo of the inverted structure (/it:, /iN:), isotopic and fixed-H counterparts (/I:, /F:) and reversibility information (/CRV:, /rA:, /rB:, /rC:). It depends on the input atom order, so it is not an identifier.'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=15&term=AuxInfo
    version:
      type: string
      enum:
      - '1'
      description: '{InChI version}: the Identifier version number that follows ''InChI='' (always a whole number; the current version of the Identifier is 1).'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=14&term=version
    identifierKind:
      type: string
      enum:
      - standard
      - non-standard
      - beta
      description: 'Kind of Identifier given by the character after the version number: ''S'' = standard InChI (fixed options; tautomer-invariant connectivity, absolute or no stereo, no bonds to metal), none = non-standard InChI (produced with creation options such as FixedH, RecMet, SUU, SRel), ''B'' = experimental features (polymers, more than 1024 atoms). Smart Data Models name for the standard / non-standard distinction of TechMan III.f.'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=15&term=identifierKind
    formula:
      type: string
      description: 'Main layer, chemical formula sublayer /{formula}: the Hill-sorted elemental formula; for several components, the formulas of the components sorted and separated by dots, with multipliers for identical components (e.g. 2H2O).'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=11&term=formula
      examples:
      - C8H10N4O2
    connections:
      type: string
      description: 'Main layer, connections sublayer /c{connections}: the bonds between the atoms other than those to non-bridging H atoms, as canonical atom numbers; components separated by '';''.'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=11&term=connections
    H_atoms:
      type: string
      description: 'Main layer, hydrogen sublayer /h{H_atoms}: the immobile (fixed) H atoms and, in parentheses, the groups of atoms sharing mobile H atoms (tautomerism).'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=11&term=H_atoms
    charge:
      type: string
      description: 'Charge layer, component charge /q{charge}: net charge of each component (surplus of protons over electrons); independent of the other layers.'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=11&term=charge
    protons:
      type: string
      pattern: ^[+-]\d+$
      description: 'Charge layer, protons /p{protons}: number of protons removed from (-) or added to (+) the substance so that a component may be represented without regard to its degree of protonation. Not hashed in the InChIKey: it gives the protonation indicator.'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=12&term=protons
    polymer:
      type: string
      description: 'Experimental polymer layer /z (InChI Software v1.05+, ''InChI=1B/''): describes polymer structural repeating units; built ''above'' the other layers without changing them (TechMan III.d.6 and IV.f).'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=58&term=polymer
    stereo:
      type: object
      description: 'Stereochemical layer of the main layer: /b, /t, /m, /s segments (TechMan III.d.3).'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=12&term=stereo
      properties:
        dbond:
          type: string
          description: 'Segment /b{stereo:dbond}: double bond (sp2, Z/E) stereo parities.'
        sp3:
          type: string
          description: 'Segment /t{stereo:sp3}: tetrahedral (sp3) stereo parities; ''?'' marks undefined or unknown, ''u'' unknown with option SLUUD.'
        sp3_inverted:
          type: string
          description: 'Segment /m{stereo:sp3:inverted}: 0 if the actual structure is the one with the given /t parities, 1 if it is the inverted one (''.'' for a component without sp3 stereo).'
        type:
          type: string
          enum:
          - '1'
          - '2'
          - '3'
          description: 'Segment /s{stereo:type}: 1 = absolute, 2 = relative, 3 = racemic stereo.'
      additionalProperties: false
    isotopic:
      type: object
      description: 'Isotopic layer (MI) /i: isotopically labelled atoms (/i{isotopic:atoms}), exchangeable isotopic H (/h{isotopic:exchangeable_H}, e.g. D, T) and the stereo changes caused by isotopes. Segments identical to the non-isotopic ones are omitted (TechMan Appendix 2).'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=13&term=isotopic
      properties:
        atoms:
          type: string
          description: 'Segment /i{isotopic:atoms}: canonical atom number with mass shift or isotopic H (e.g. 1D3).'
        exchangeable_H:
          type: string
          description: 'Segment /h{isotopic:exchangeable_H}: exchangeable isotopic hydrogen atoms.'
        stereo:
          type: object
          description: 'Stereochemical layer (TechMan III.d.3 and Figure 2): /b double bond (sp2, Z/E) stereo, /t tetrahedral (sp3) stereo and allenes, /m inversion flag of sp3 stereo, /s stereo type. Values are the segment contents without the ''/letter'' prefix.'
          properties:
            dbond:
              type: string
              description: 'Segment /b{stereo:dbond}: double bond (sp2, Z/E) stereo parities.'
            sp3:
              type: string
              description: 'Segment /t{stereo:sp3}: tetrahedral (sp3) stereo parities; ''?'' marks undefined or unknown, ''u'' unknown with option SLUUD.'
            sp3_inverted:
              type: string
              description: 'Segment /m{stereo:sp3:inverted}: 0 if the actual structure is the one with the given /t parities, 1 if it is the inverted one (''.'' for a component without sp3 stereo).'
            type:
              type: string
              enum:
              - '1'
              - '2'
              - '3'
              description: 'Segment /s{stereo:type}: 1 = absolute, 2 = relative, 3 = racemic stereo.'
          additionalProperties: false
      additionalProperties: false
    fixed_H:
      type: object
      description: 'Fixed-H layer (F) /f, non-standard InChI only (option FixedH): binds the potentially mobile H atoms to the atoms of the input structure (tautomers distinguished), with its own formula, fixed H, charge, stereo and isotopic (FI) segments and the transposition /o of components. Earlier layers are not affected.'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=14&term=fixed_H
      properties:
        formula:
          type: string
          description: Segment /f{fixed_H:formula} (empty = same as the main formula).
        H_fixed:
          type: string
          description: 'Segment /h{fixed_H:H_fixed}: locations of the fixed H atoms.'
        charge:
          type: string
          description: Segment /q{fixed_H:charge}.
        stereo:
          type: object
          description: 'Stereochemical layer (TechMan III.d.3 and Figure 2): /b double bond (sp2, Z/E) stereo, /t tetrahedral (sp3) stereo and allenes, /m inversion flag of sp3 stereo, /s stereo type. Values are the segment contents without the ''/letter'' prefix.'
          properties:
            dbond:
              type: string
              description: 'Segment /b{stereo:dbond}: double bond (sp2, Z/E) stereo parities.'
            sp3:
              type: string
              description: 'Segment /t{stereo:sp3}: tetrahedral (sp3) stereo parities; ''?'' marks undefined or unknown, ''u'' unknown with option SLUUD.'
            sp3_inverted:
              type: string
              description: 'Segment /m{stereo:sp3:inverted}: 0 if the actual structure is the one with the given /t parities, 1 if it is the inverted one (''.'' for a component without sp3 stereo).'
            type:
              type: string
              enum:
              - '1'
              - '2'
              - '3'
              description: 'Segment /s{stereo:type}: 1 = absolute, 2 = relative, 3 = racemic stereo.'
          additionalProperties: false
        isotopic:
          type: object
          description: 'Fixed-H isotopic part (FI): /i{fixed_H:isotopic:atoms} and its stereo.'
          properties:
            atoms:
              type: string
            stereo:
              type: object
              description: 'Stereochemical layer (TechMan III.d.3 and Figure 2): /b double bond (sp2, Z/E) stereo, /t tetrahedral (sp3) stereo and allenes, /m inversion flag of sp3 stereo, /s stereo type. Values are the segment contents without the ''/letter'' prefix.'
              properties:
                dbond:
                  type: string
                  description: 'Segment /b{stereo:dbond}: double bond (sp2, Z/E) stereo parities.'
                sp3:
                  type: string
                  description: 'Segment /t{stereo:sp3}: tetrahedral (sp3) stereo parities; ''?'' marks undefined or unknown, ''u'' unknown with option SLUUD.'
                sp3_inverted:
                  type: string
                  description: 'Segment /m{stereo:sp3:inverted}: 0 if the actual structure is the one with the given /t parities, 1 if it is the inverted one (''.'' for a component without sp3 stereo).'
                type:
                  type: string
                  enum:
                  - '1'
                  - '2'
                  - '3'
                  description: 'Segment /s{stereo:type}: 1 = absolute, 2 = relative, 3 = racemic stereo.'
              additionalProperties: false
          additionalProperties: false
        transposition:
          type: string
          description: 'Segment /o{transposition}: order of components in the fixed-H layer when it differs from the main layer.'
      additionalProperties: false
    reconnected:
      type: string
      pattern: ^/r
      description: 'Reconnected layer /r (non-standard InChI only, option RecMet): the complete Identifier of the structure with the bonds to metal atoms restored, kept as the ''/r...'' string (TechMan Appendix 3).'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=93&term=reconnected
    InChIKeyFirstBlock:
      type: string
      pattern: ^[A-Z]{14}$
      description: 'First block of the InChIKey: 14-character hash of the basic (mobile-H) InChI layer; it encodes the molecular skeleton (connectivity) and is the same for all stereoisomers, isotopologues and protonation states of a skeleton.'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=70&term=InChIKeyFirstBlock
    InChIKeySecondBlock:
      type: string
      pattern: ^[A-Z]{8}$
      description: 'Second block of the InChIKey: 8-character hash of the remaining layers except /p (stereochemistry and isotopic substitution; in a non-standard InChIKey also fixed tautomeric H).'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=70&term=InChIKeySecondBlock
    InChIKeyFlag:
      type: string
      enum:
      - S
      - N
      description: 'Flag character of the InChIKey: ''S'' standard InChIKey (from a standard InChI), ''N'' non-standard.'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=71&term=InChIKeyFlag
    InChIKeyVersion:
      type: string
      pattern: ^[A-Z]$
      description: 'Version character of the InChIKey: ''A'' for InChI version 1, ''B'' for version 2, etc.'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=71&term=InChIKeyVersion
    InChIKeyProtonation:
      type: string
      pattern: ^[A-Z]$
      description: 'Protonation indicator, last character of the InChIKey: N = neutral (0 protons), M/L/K... = -1/-2/-3..., O/P/Q... = +1/+2/+3..., up to B = -12 and Z = +12; A = fewer than -12 or more than +12.'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/InChI_TechMan.pdf#page=71&term=InChIKeyProtonation
    options:
      type: array
      uniqueItems: true
      items:
        type: string
        enum:
        - SNon
        - NEWPSOFF
        - DoNotAddH
        - LooseTSACheck
        - SRel
        - SRac
        - SUCF
        - SUU
        - SLUUD
        - RecMet
        - FixedH
        - KET
        - 15T
        - LargeMolecules
        - Polymers
        - Polymers105
        - FoldCRU
        - NoFrameShift
        - NPZz
        - SAtZz
      description: InChI Software options used to produce the Identifier (User Guide, Tables 1-4, without the '-' or '/' prefix). Structure perception options (SNon, NEWPSOFF, DoNotAddH, LooseTSACheck) keep a standard InChI; stereo interpretation (SRel, SRac, SUCF), creation (SUU, SLUUD, RecMet, FixedH) and experimental options produce a non-standard or beta InChI. Empty or absent = defaults (standard InChI). Output and I/O options are not listed.
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/blob/v1.07.5/INCHI-1-DOC/UserGuide/InChI_UserGuide.md#inchi-software-options
    softwareVersion:
      type: string
      description: 'Version of the InChI Software (library or executable) that produced the Identifier, e.g. 1.07.5. Smart Data Models addition for provenance: the Identifier itself only carries the Identifier version (1).'
      x-ngsi:
        type: Property
        model: https://github.com/IUPAC-InChI/InChI/releases
  type: object
  description: 'The InChI (IUPAC International Chemical Identifier) of one chemical structure: the InChI string, its InChIKey, the optional AuxInfo line, the InChI layers parsed out of the string (formula, connections, H atoms, charge, protons, stereo, isotopic, fixed-H, reconnected, polymer) and the options used to generate it. InChI is an identifier and a layered string format, not a data model: this entity is a Smart Data Models record of that identifier (InChI Technical Manual and User Guide, InChI Software v1.07.5).'
  required:
  - id
  - type
  - InChI
  x-version: 0.0.1
  x-model-tags: InChI,InChIKey,IUPAC,Chemistry,ChemicalIdentifier
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/inchi/models/ChemicalStructureIdentifier/schema.json
  x-license-url: https://spdx.org/licenses/MIT.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### ChemicalStructureIdentifier NGSI-v2 key-values Example

Here is an example of a ChemicalStructureIdentifier in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ChemicalStructureIdentifier:QNAYBMKLOCPYGJ-REOHCLBHSA-N",
  "type": "ChemicalStructureIdentifier",
  "InChI": "InChI=1S/C3H7NO2/c1-2(4)3(5)6/h2H,4H2,1H3,(H,5,6)/t2-/m0/s1",
  "InChIKey": "QNAYBMKLOCPYGJ-REOHCLBHSA-N",
  "AuxInfo": "AuxInfo=1/1/N:1,2,3,6,4,5/E:(5,6)/it:im/rA:6CC.oCOON/rB:s1;s2;d3;s3;s2;/rC:;;;;;;",
  "version": "1",
  "identifierKind": "standard",
  "formula": "C3H7NO2",
  "connections": "1-2(4)3(5)6",
  "H_atoms": "2H,4H2,1H3,(H,5,6)",
  "stereo": {
    "sp3": "2-",
    "sp3_inverted": "0",
    "type": "1"
  },
  "InChIKeyFirstBlock": "QNAYBMKLOCPYGJ",
  "InChIKeySecondBlock": "REOHCLBH",
  "InChIKeyFlag": "S",
  "InChIKeyVersion": "A",
  "InChIKeyProtonation": "N",
  "softwareVersion": "1.07.3",
  "dataProvider": "PubChem (NCBI/NLM)",
  "source": "PubChem CID 5950, https://pubchem.ncbi.nlm.nih.gov/compound/5950 (L-alanine; InChI and InChIKey as published by PubChem, US government public domain). AuxInfo computed from PubChem's isomeric SMILES C[C@@H](C(=O)O)N with the InChI library 1.07.3 and default options; layers parsed from the InChI string."
}
```

</details>

#### ChemicalStructureIdentifier NGSI-v2 normalized Example

Here is an example of a ChemicalStructureIdentifier in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ChemicalStructureIdentifier:QNAYBMKLOCPYGJ-REOHCLBHSA-N",
  "type": "ChemicalStructureIdentifier",
  "InChI": {
    "type": "Text",
    "value": "InChI=1S/C3H7NO2/c1-2(4)3(5)6/h2H,4H2,1H3,(H,5,6)/t2-/m0/s1"
  },
  "InChIKey": {
    "type": "Text",
    "value": "QNAYBMKLOCPYGJ-REOHCLBHSA-N"
  },
  "AuxInfo": {
    "type": "Text",
    "value": "AuxInfo=1/1/N:1,2,3,6,4,5/E:(5,6)/it:im/rA:6CC.oCOON/rB:s1;s2;d3;s3;s2;/rC:;;;;;;"
  },
  "version": {
    "type": "Text",
    "value": "1"
  },
  "identifierKind": {
    "type": "Text",
    "value": "standard"
  },
  "formula": {
    "type": "Text",
    "value": "C3H7NO2"
  },
  "connections": {
    "type": "Text",
    "value": "1-2(4)3(5)6"
  },
  "H_atoms": {
    "type": "Text",
    "value": "2H,4H2,1H3,(H,5,6)"
  },
  "stereo": {
    "type": "StructuredValue",
    "value": {
      "sp3": "2-",
      "sp3_inverted": "0",
      "type": "1"
    }
  },
  "InChIKeyFirstBlock": {
    "type": "Text",
    "value": "QNAYBMKLOCPYGJ"
  },
  "InChIKeySecondBlock": {
    "type": "Text",
    "value": "REOHCLBH"
  },
  "InChIKeyFlag": {
    "type": "Text",
    "value": "S"
  },
  "InChIKeyVersion": {
    "type": "Text",
    "value": "A"
  },
  "InChIKeyProtonation": {
    "type": "Text",
    "value": "N"
  },
  "softwareVersion": {
    "type": "Text",
    "value": "1.07.3"
  },
  "dataProvider": {
    "type": "Text",
    "value": "PubChem (NCBI/NLM)"
  },
  "source": {
    "type": "Text",
    "value": "PubChem CID 5950, https://pubchem.ncbi.nlm.nih.gov/compound/5950 (L-alanine; InChI and InChIKey as published by PubChem, US government public domain). AuxInfo computed from PubChem's isomeric SMILES C[C@@H](C(=O)O)N with the InChI library 1.07.3 and default options; layers parsed from the InChI string."
  }
}
```

</details>

#### ChemicalStructureIdentifier NGSI-LD key-values Example

Here is an example of a ChemicalStructureIdentifier in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ChemicalStructureIdentifier:QNAYBMKLOCPYGJ-REOHCLBHSA-N",
  "type": "ChemicalStructureIdentifier",
  "InChI": "InChI=1S/C3H7NO2/c1-2(4)3(5)6/h2H,4H2,1H3,(H,5,6)/t2-/m0/s1",
  "InChIKey": "QNAYBMKLOCPYGJ-REOHCLBHSA-N",
  "AuxInfo": "AuxInfo=1/1/N:1,2,3,6,4,5/E:(5,6)/it:im/rA:6CC.oCOON/rB:s1;s2;d3;s3;s2;/rC:;;;;;;",
  "version": "1",
  "identifierKind": "standard",
  "formula": "C3H7NO2",
  "connections": "1-2(4)3(5)6",
  "H_atoms": "2H,4H2,1H3,(H,5,6)",
  "stereo": {
    "sp3": "2-",
    "sp3_inverted": "0",
    "type": "1"
  },
  "InChIKeyFirstBlock": "QNAYBMKLOCPYGJ",
  "InChIKeySecondBlock": "REOHCLBH",
  "InChIKeyFlag": "S",
  "InChIKeyVersion": "A",
  "InChIKeyProtonation": "N",
  "softwareVersion": "1.07.3",
  "dataProvider": "PubChem (NCBI/NLM)",
  "source": "PubChem CID 5950, https://pubchem.ncbi.nlm.nih.gov/compound/5950 (L-alanine; InChI and InChIKey as published by PubChem, US government public domain). AuxInfo computed from PubChem's isomeric SMILES C[C@@H](C(=O)O)N with the InChI library 1.07.3 and default options; layers parsed from the InChI string.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/inchi/models/ChemicalStructureIdentifier/context.jsonld"
  ]
}
```

</details>

#### ChemicalStructureIdentifier NGSI-LD normalized Example

Here is an example of a ChemicalStructureIdentifier in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:ChemicalStructureIdentifier:QNAYBMKLOCPYGJ-REOHCLBHSA-N",
  "type": "ChemicalStructureIdentifier",
  "InChI": {
    "type": "Property",
    "value": "InChI=1S/C3H7NO2/c1-2(4)3(5)6/h2H,4H2,1H3,(H,5,6)/t2-/m0/s1"
  },
  "InChIKey": {
    "type": "Property",
    "value": "QNAYBMKLOCPYGJ-REOHCLBHSA-N"
  },
  "AuxInfo": {
    "type": "Property",
    "value": "AuxInfo=1/1/N:1,2,3,6,4,5/E:(5,6)/it:im/rA:6CC.oCOON/rB:s1;s2;d3;s3;s2;/rC:;;;;;;"
  },
  "version": {
    "type": "Property",
    "value": "1"
  },
  "identifierKind": {
    "type": "Property",
    "value": "standard"
  },
  "formula": {
    "type": "Property",
    "value": "C3H7NO2"
  },
  "connections": {
    "type": "Property",
    "value": "1-2(4)3(5)6"
  },
  "H_atoms": {
    "type": "Property",
    "value": "2H,4H2,1H3,(H,5,6)"
  },
  "stereo": {
    "type": "Property",
    "value": {
      "sp3": "2-",
      "sp3_inverted": "0",
      "type": "1"
    }
  },
  "InChIKeyFirstBlock": {
    "type": "Property",
    "value": "QNAYBMKLOCPYGJ"
  },
  "InChIKeySecondBlock": {
    "type": "Property",
    "value": "REOHCLBH"
  },
  "InChIKeyFlag": {
    "type": "Property",
    "value": "S"
  },
  "InChIKeyVersion": {
    "type": "Property",
    "value": "A"
  },
  "InChIKeyProtonation": {
    "type": "Property",
    "value": "N"
  },
  "softwareVersion": {
    "type": "Property",
    "value": "1.07.3"
  },
  "dataProvider": {
    "type": "Property",
    "value": "PubChem (NCBI/NLM)"
  },
  "source": {
    "type": "Property",
    "value": "PubChem CID 5950, https://pubchem.ncbi.nlm.nih.gov/compound/5950 (L-alanine; InChI and InChIKey as published by PubChem, US government public domain). AuxInfo computed from PubChem's isomeric SMILES C[C@@H](C(=O)O)N with the InChI library 1.07.3 and default options; layers parsed from the InChI string."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/inchi/models/ChemicalStructureIdentifier/context.jsonld"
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
