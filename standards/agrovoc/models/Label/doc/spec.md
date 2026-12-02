<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Label
=============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A reified lexical label (skosxl:Label). AGROVOC publishes every preferred, alternative and hidden label as its own resource with an AgrovocCode notation, a term type and term-to-term relations (acronyms, synonyms, scientific names, old names, symbols). Attributes are the properties actually used on AGROVOC labels in release 2026-11-05 (counted on the AGROVOC SPARQL endpoint), named exactly as in SKOS, SKOS-XL, DCMI and the Agrontology.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Label:&lt;AGROVOC local id&gt; (e.g. c_8373, xl_en_1299522993458, agrovoc).
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Label'
- `dateCreated[date-time]`: Entity creation timestamp (NGSI-LD system attribute; the source's own dct:created is 'created'). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification (NGSI-LD system attribute; the source's own dct:modified is 'modified'). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `sameAs[uri]`: Not an AGROVOC statement (Smart Data Models addition): the canonical AGROVOC IRI of this resource (http://aims.fao.org/aos/agrovoc/&lt;local id&gt;), which the NGSI-LD entity id is derived from. Model: [http://www.w3.org/2002/07/owl#sameAs](http://www.w3.org/2002/07/owl#sameAs)
- `literalForm[object]`: The lexical form of a reified label (a language-tagged string). Used 1,266,017 times on 1,266,017 AGROVOC labels (release 2026-11-05). Language map: one string per BCP 47 language tag (can be exchanged as an NGSI-LD LanguageProperty). Model: [http://www.w3.org/2008/05/skos-xl#literalForm](http://www.w3.org/2008/05/skos-xl#literalForm)
- `notation[string]`: A string of characters used to uniquely identify a concept or label within the scope of the vocabulary (in AGROVOC, the AgrovocCode). Used 1,266,001 times on 1,266,017 AGROVOC labels (release 2026-11-05). Model: [http://www.w3.org/2004/02/skos/core#notation](http://www.w3.org/2004/02/skos/core#notation)
- `created[string]`: Date of creation of the resource (xsd:dateTime as published; some values have no timezone). Used 1,265,923 times on 1,266,017 AGROVOC labels (release 2026-11-05). Model: [http://purl.org/dc/terms/created](http://purl.org/dc/terms/created)
- `hasTermType[string]`: Agrontology 'Has term type'. Used 270,261 times on 1,266,017 AGROVOC labels (release 2026-11-05). Model: [http://aims.fao.org/aos/agrontology#hasTermType](http://aims.fao.org/aos/agrontology#hasTermType)
- `modified[string]`: Date on which the resource was last changed (xsd:dateTime as published; some values have no timezone). Used 174,633 times on 1,266,017 AGROVOC labels (release 2026-11-05). Model: [http://purl.org/dc/terms/modified](http://purl.org/dc/terms/modified)
- `isAcronymOf[array]`: Agrontology 'Is acronym of'. Y &lt;is acronym of&gt; X. An acronym is an abbreviation formed from the initial letters of other words, often pronounced as a word. “AIDS” &lt;is acronym of&gt;”acquired immunodeficiency syndrome”. Used 120,976 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:&lt;label id&gt;). Model: [http://aims.fao.org/aos/agrontology#isAcronymOf](http://aims.fao.org/aos/agrontology#isAcronymOf)
- `hasSynonym[array]`: Agrontology 'Has synonym'. X &lt;has synonym&gt; Y. Y &lt;has synonym&gt; X. “Bulgaria”&lt;has synonym&gt;”Republic of Bulgaria”. Used to distinguish an exact and current synonym from obsolete terms which might have been used in the past (for that, use &lt;has old name&gt;). Use only between labels for the same concept in a specific language. Used 119,582 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:&lt;label id&gt;). Model: [http://aims.fao.org/aos/agrontology#hasSynonym](http://aims.fao.org/aos/agrontology#hasSynonym)
- `hasRelatedTerm[array]`: Used 47,783 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:&lt;label id&gt;). Model: [http://aims.fao.org/aos/agrontology#hasRelatedTerm](http://aims.fao.org/aos/agrontology#hasRelatedTerm)
- `hasScientificName[array]`: Agrontology 'Has scientific name'. X &lt;has scientific name&gt; Y. E.g. “sea trout” &lt;has scientific name&gt; Salmo trutta”. Label-to-label relationship for use within a concept. Use when common name and scientific name are not separate concepts, or when a separate relation between scientific and common name is needed for a specific language. When common name and scientific name are separate concepts, use concept-to-concept relation &lt;has taxonomic concept/has common name concept&gt;. Used 16,980 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:&lt;label id&gt;). Model: [http://aims.fao.org/aos/agrontology#hasScientificName](http://aims.fao.org/aos/agrontology#hasScientificName)
- `scientificNameOf[array]`: Agrontology 'Scientific name of'. Y &lt;scientific name of&gt; X. E.g. “Salmo trutta” &lt;scientific name of&gt; sea trout”. Label-to-label relationship for use within a concept. Use when common name and scientific name are not separate concepts, or when a separate relation between scientific and common name is needed for a specific language. When common name and scientific name are separate concepts, use concept-to-concept relation &lt;has taxonomic concept/has common name concept&gt;. Used 16,980 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:&lt;label id&gt;). Model: [http://aims.fao.org/aos/agrontology#scientificNameOf](http://aims.fao.org/aos/agrontology#scientificNameOf)
- `isReplacedBy[array]`: A related resource that supplants, displaces or supersedes the described resource. Used 5,514 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Concept or Label entities (urn:ngsi-ld:Concept:... or urn:ngsi-ld:Label:...). Model: [http://purl.org/dc/terms/isReplacedBy](http://purl.org/dc/terms/isReplacedBy)
- `hasAcronym[array]`: Agrontology 'Has acronym'. X &lt;has acronym&gt; Y. An acronym is an abbreviation formed from the initial letters of other words, often pronounced as a word. E.g. “acquired immunodeficiency syndrome” &lt;has acronym&gt;”AIDS”. Used 1,622 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:&lt;label id&gt;). Model: [http://aims.fao.org/aos/agrontology#hasAcronym](http://aims.fao.org/aos/agrontology#hasAcronym)
- `changeNote[object]`: A note about a modification to a concept or label. Used 1,250 times on 1,266,017 AGROVOC labels (release 2026-11-05). Language map: a list of strings per BCP 47 language tag. Model: [http://www.w3.org/2004/02/skos/core#changeNote](http://www.w3.org/2004/02/skos/core#changeNote)
- `hasOldName[array]`: Agrontology 'Has old name'. X &lt;has old name&gt; Y. Use for obsolete labels, such as old names of countries. E.g. “Bulgaria”&lt;has old name&gt;”People’s Republic of Bulgaria”. Use only between labels for the same concept in a specific language. Used 988 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:&lt;label id&gt;). Model: [http://aims.fao.org/aos/agrontology#hasOldName](http://aims.fao.org/aos/agrontology#hasOldName)
- `isOldNameOf[array]`: Agrontology 'Is old name of'. Y &lt;is old name of&gt; X. Use for obsolete labels , like old names of countries. E.g. “People’s Republic of Bulgaria” &lt;is old name of&gt; ”Bulgaria”. Use only for labels for the same concept in a specific language. Used 988 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:&lt;label id&gt;). Model: [http://aims.fao.org/aos/agrontology#isOldNameOf](http://aims.fao.org/aos/agrontology#isOldNameOf)
- `hasSymbol[array]`: Agrontology 'Has symbol'. X &lt;has symbol&gt; Y. “iron” has symbol ”Fe (symbol)”. Use for disambiguation of chemical element symbols from other similar abbreviations. Used 707 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:&lt;label id&gt;). Model: [http://aims.fao.org/aos/agrontology#hasSymbol](http://aims.fao.org/aos/agrontology#hasSymbol)
- `isSymbolFor[array]`: Agrontology 'Is symbol for'. Y &lt;is symbol for&gt; X. ”Fe (symbol)” &lt;is symbol for&gt; “iron”. Use for disambiguation of chemical element symbols from other similar abbreviations. Used 707 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:&lt;label id&gt;). Model: [http://aims.fao.org/aos/agrontology#isSymbolFor](http://aims.fao.org/aos/agrontology#isSymbolFor)
- `deprecated[boolean]`: True if the resource is deprecated. Used 363 times on 1,266,017 AGROVOC labels (release 2026-11-05). Model: [http://www.w3.org/2002/07/owl#deprecated](http://www.w3.org/2002/07/owl#deprecated)
- `editorialNote[object]`: A note for an editor, translator or maintainer of the vocabulary. Used 3 times on 1,266,017 AGROVOC labels (release 2026-11-05). Language map: a list of strings per BCP 47 language tag. Model: [http://www.w3.org/2004/02/skos/core#editorialNote](http://www.w3.org/2004/02/skos/core#editorialNote)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `literalForm`
- `notation`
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
Label:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Label:<AGROVOC local id> (e.g. c_8373, xl_en_1299522993458, agrovoc).'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Label
      description: NGSI-LD Entity type. It must be equal to 'Label'
      x-ngsi:
        type: Property
    dateCreated:
      type: string
      format: date-time
      description: Entity creation timestamp (NGSI-LD system attribute; the source's own dct:created is 'created').
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification (NGSI-LD system attribute; the source's own dct:modified is 'modified').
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
    sameAs:
      type: string
      format: uri
      description: 'Not an AGROVOC statement (Smart Data Models addition): the canonical AGROVOC IRI of this resource (http://aims.fao.org/aos/agrovoc/<local id>), which the NGSI-LD entity id is derived from.'
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2002/07/owl#sameAs
    literalForm:
      type: object
      propertyNames:
        pattern: ^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$
      additionalProperties:
        type: string
      description: 'The lexical form of a reified label (a language-tagged string). Used 1,266,017 times on 1,266,017 AGROVOC labels (release 2026-11-05). Language map: one string per BCP 47 language tag (can be exchanged as an NGSI-LD LanguageProperty).'
      x-ngsi:
        type: Property
        model: http://www.w3.org/2008/05/skos-xl#literalForm
    notation:
      type: string
      description: A string of characters used to uniquely identify a concept or label within the scope of the vocabulary (in AGROVOC, the AgrovocCode). Used 1,266,001 times on 1,266,017 AGROVOC labels (release 2026-11-05).
      x-ngsi:
        type: Property
        model: http://www.w3.org/2004/02/skos/core#notation
    created:
      type: string
      pattern: ^-?\d{4,}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})?$
      description: Date of creation of the resource (xsd:dateTime as published; some values have no timezone). Used 1,265,923 times on 1,266,017 AGROVOC labels (release 2026-11-05).
      x-ngsi:
        type: Property
        model: http://purl.org/dc/terms/created
    hasTermType:
      type: string
      description: Agrontology 'Has term type'. Used 270,261 times on 1,266,017 AGROVOC labels (release 2026-11-05).
      x-ngsi:
        type: Property
        model: http://aims.fao.org/aos/agrontology#hasTermType
    modified:
      type: string
      pattern: ^-?\d{4,}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})?$
      description: Date on which the resource was last changed (xsd:dateTime as published; some values have no timezone). Used 174,633 times on 1,266,017 AGROVOC labels (release 2026-11-05).
      x-ngsi:
        type: Property
        model: http://purl.org/dc/terms/modified
    isAcronymOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is acronym of'. Y <is acronym of> X. An acronym is an abbreviation formed from the initial letters of other words, often pronounced as a word. “AIDS” <is acronym of>”acquired immunodeficiency syndrome”. Used 120,976 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:<label id>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isAcronymOf
    hasSynonym:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has synonym'. X <has synonym> Y. Y <has synonym> X. “Bulgaria”<has synonym>”Republic of Bulgaria”. Used to distinguish an exact and current synonym from obsolete terms which might have been used in the past (for that, use <has old name>). Use only between labels for the same concept in a specific language. Used 119,582 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:<label id>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasSynonym
    hasRelatedTerm:
      type: array
      items:
        type: string
        format: uri
      description: ' Used 47,783 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:<label id>).'
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasRelatedTerm
    hasScientificName:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has scientific name'. X <has scientific name> Y. E.g. “sea trout” <has scientific name> Salmo trutta”. Label-to-label relationship for use within a concept. Use when common name and scientific name are not separate concepts, or when a separate relation between scientific and common name is needed for a specific language. When common name and scientific name are separate concepts, use concept-to-concept relation <has taxonomic concept/has common name concept>. Used 16,980 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:<label id>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasScientificName
    scientificNameOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Scientific name of'. Y <scientific name of> X. E.g. “Salmo trutta” <scientific name of> sea trout”. Label-to-label relationship for use within a concept. Use when common name and scientific name are not separate concepts, or when a separate relation between scientific and common name is needed for a specific language. When common name and scientific name are separate concepts, use concept-to-concept relation <has taxonomic concept/has common name concept>. Used 16,980 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:<label id>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#scientificNameOf
    isReplacedBy:
      type: array
      items:
        type: string
        format: uri
      description: A related resource that supplants, displaces or supersedes the described resource. Used 5,514 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Concept or Label entities (urn:ngsi-ld:Concept:... or urn:ngsi-ld:Label:...).
      x-ngsi:
        type: Relationship
        model: http://purl.org/dc/terms/isReplacedBy
    hasAcronym:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has acronym'. X <has acronym> Y. An acronym is an abbreviation formed from the initial letters of other words, often pronounced as a word. E.g. “acquired immunodeficiency syndrome” <has acronym>”AIDS”. Used 1,622 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:<label id>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasAcronym
    changeNote:
      type: object
      propertyNames:
        pattern: ^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$
      additionalProperties:
        type: array
        items:
          type: string
      description: 'A note about a modification to a concept or label. Used 1,250 times on 1,266,017 AGROVOC labels (release 2026-11-05). Language map: a list of strings per BCP 47 language tag.'
      x-ngsi:
        type: Property
        model: http://www.w3.org/2004/02/skos/core#changeNote
    hasOldName:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has old name'. X <has old name> Y. Use for obsolete labels, such as old names of countries. E.g. “Bulgaria”<has old name>”People’s Republic of Bulgaria”. Use only between labels for the same concept in a specific language. Used 988 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:<label id>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasOldName
    isOldNameOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is old name of'. Y <is old name of> X. Use for obsolete labels , like old names of countries. E.g. “People’s Republic of Bulgaria” <is old name of> ”Bulgaria”. Use only for labels for the same concept in a specific language. Used 988 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:<label id>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isOldNameOf
    hasSymbol:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has symbol'. X <has symbol> Y. “iron” has symbol ”Fe (symbol)”. Use for disambiguation of chemical element symbols from other similar abbreviations. Used 707 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:<label id>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasSymbol
    isSymbolFor:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is symbol for'. Y <is symbol for> X. ”Fe (symbol)” <is symbol for> “iron”. Use for disambiguation of chemical element symbols from other similar abbreviations. Used 707 times on 1,266,017 AGROVOC labels (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:<label id>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isSymbolFor
    deprecated:
      type: boolean
      description: True if the resource is deprecated. Used 363 times on 1,266,017 AGROVOC labels (release 2026-11-05).
      x-ngsi:
        type: Property
        model: http://www.w3.org/2002/07/owl#deprecated
    editorialNote:
      type: object
      propertyNames:
        pattern: ^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$
      additionalProperties:
        type: array
        items:
          type: string
      description: 'A note for an editor, translator or maintainer of the vocabulary. Used 3 times on 1,266,017 AGROVOC labels (release 2026-11-05). Language map: a list of strings per BCP 47 language tag.'
      x-ngsi:
        type: Property
        model: http://www.w3.org/2004/02/skos/core#editorialNote
  type: object
  description: A reified lexical label (skosxl:Label). AGROVOC publishes every preferred, alternative and hidden label as its own resource with an AgrovocCode notation, a term type and term-to-term relations (acronyms, synonyms, scientific names, old names, symbols). Attributes are the properties actually used on AGROVOC labels in release 2026-11-05 (counted on the AGROVOC SPARQL endpoint), named exactly as in SKOS, SKOS-XL, DCMI and the Agrontology.
  required:
  - id
  - type
  - literalForm
  - notation
  x-version: 0.0.1
  x-model-tags: AGROVOC,FAO,SKOS,SKOS-XL,Agrontology,Thesaurus,Agrifood
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/agrovoc/models/Label/schema.json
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

#### Label NGSI-v2 key-values Example

Here is an example of a Label in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Label:xl_en_1299522993458",
  "type": "Label",
  "literalForm": {
    "en": "FAO"
  },
  "notation": "2791",
  "created": "1981-01-09T00:00:00Z",
  "hasTermType": "Acronym",
  "isAcronymOf": [
    "urn:ngsi-ld:Label:xl_en_1299522995833"
  ],
  "sameAs": "http://aims.fao.org/aos/agrovoc/xl_en_1299522993458",
  "source": "AGROVOC release 2026-11-05, record http://aims.fao.org/aos/agrovoc/xl_en_1299522993458 retrieved from the AGROVOC SPARQL endpoint https://agrovoc.fao.org/sparql (FAO, CC-BY-4.0)",
  "dataProvider": "FAO AGROVOC"
}
```

</details>

#### Label NGSI-v2 normalized Example

Here is an example of a Label in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Label:xl_en_1299522993458",
  "type": "Label",
  "literalForm": {
    "type": "StructuredValue",
    "value": {
      "en": "FAO"
    }
  },
  "notation": {
    "type": "Text",
    "value": "2791"
  },
  "created": {
    "type": "Text",
    "value": "1981-01-09T00:00:00Z"
  },
  "hasTermType": {
    "type": "Text",
    "value": "Acronym"
  },
  "isAcronymOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Label:xl_en_1299522995833"
    ]
  },
  "sameAs": {
    "type": "URL",
    "value": "http://aims.fao.org/aos/agrovoc/xl_en_1299522993458"
  },
  "source": {
    "type": "Text",
    "value": "AGROVOC release 2026-11-05, record http://aims.fao.org/aos/agrovoc/xl_en_1299522993458 retrieved from the AGROVOC SPARQL endpoint https://agrovoc.fao.org/sparql (FAO, CC-BY-4.0)"
  },
  "dataProvider": {
    "type": "Text",
    "value": "FAO AGROVOC"
  }
}
```

</details>

#### Label NGSI-LD key-values Example

Here is an example of a Label in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Label:xl_en_1299522993458",
  "type": "Label",
  "literalForm": {
    "en": "FAO"
  },
  "notation": "2791",
  "created": "1981-01-09T00:00:00Z",
  "hasTermType": "Acronym",
  "isAcronymOf": [
    "urn:ngsi-ld:Label:xl_en_1299522995833"
  ],
  "sameAs": "http://aims.fao.org/aos/agrovoc/xl_en_1299522993458",
  "source": "AGROVOC release 2026-11-05, record http://aims.fao.org/aos/agrovoc/xl_en_1299522993458 retrieved from the AGROVOC SPARQL endpoint https://agrovoc.fao.org/sparql (FAO, CC-BY-4.0)",
  "dataProvider": "FAO AGROVOC",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/agrovoc/models/Label/context.jsonld"
  ]
}
```

</details>

#### Label NGSI-LD normalized Example

Here is an example of a Label in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Label:xl_en_1299522993458",
  "type": "Label",
  "literalForm": {
    "type": "Property",
    "value": {
      "en": "FAO"
    }
  },
  "notation": {
    "type": "Property",
    "value": "2791"
  },
  "created": {
    "type": "Property",
    "value": "1981-01-09T00:00:00Z"
  },
  "hasTermType": {
    "type": "Property",
    "value": "Acronym"
  },
  "isAcronymOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Label:xl_en_1299522995833"
    ]
  },
  "sameAs": {
    "type": "Relationship",
    "object": "http://aims.fao.org/aos/agrovoc/xl_en_1299522993458"
  },
  "source": {
    "type": "Property",
    "value": "AGROVOC release 2026-11-05, record http://aims.fao.org/aos/agrovoc/xl_en_1299522993458 retrieved from the AGROVOC SPARQL endpoint https://agrovoc.fao.org/sparql (FAO, CC-BY-4.0)"
  },
  "dataProvider": {
    "type": "Property",
    "value": "FAO AGROVOC"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/agrovoc/models/Label/context.jsonld"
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
