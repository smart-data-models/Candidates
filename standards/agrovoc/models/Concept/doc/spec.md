<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Concept
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC-BY-4.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **An idea or notion; a unit of thought (skos:Concept). In AGROVOC, one of about 42,100 concepts covering agriculture, food, nutrition, fisheries, forestry, environment and related domains, labelled in up to 42 languages and linked by SKOS hierarchical/associative relations, mappings to other vocabularies, and the Agrontology's specific relations (e.g. hasPest, isProducedBy, hasTaxonomicRank). Attributes are the properties actually used on AGROVOC concepts in release 2026-11-05 (counted on the AGROVOC SPARQL endpoint), named exactly as in SKOS, SKOS-XL, DCMI and the Agrontology.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Concept:&lt;AGROVOC local id&gt; (e.g. c_8373, xl_en_1299522993458, agrovoc).
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Concept'
- `dateCreated[date-time]`: Entity creation timestamp (NGSI-LD system attribute; the source's own dct:created is 'created'). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification (NGSI-LD system attribute; the source's own dct:modified is 'modified'). Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `sameAs[uri]`: Not an AGROVOC statement (Smart Data Models addition): the canonical AGROVOC IRI of this resource (http://aims.fao.org/aos/agrovoc/&lt;local id&gt;), which the NGSI-LD entity id is derived from. Model: [http://www.w3.org/2002/07/owl#sameAs](http://www.w3.org/2002/07/owl#sameAs)
- `prefLabel[object]`: The preferred lexical label for a resource, in a given language. Used 1,078,886 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: one string per BCP 47 language tag (can be exchanged as an NGSI-LD LanguageProperty). Model: [http://www.w3.org/2004/02/skos/core#prefLabel](http://www.w3.org/2004/02/skos/core#prefLabel)
- `skosxl:prefLabel[array]`: The preferred label of the concept, as a reified skosxl:Label resource (one per language). Used 1,078,886 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:&lt;label id&gt;). Model: [http://www.w3.org/2008/05/skos-xl#prefLabel](http://www.w3.org/2008/05/skos-xl#prefLabel)
- `altLabel[object]`: An alternative lexical label for a resource (synonyms, near-synonyms, abbreviations, acronyms, spelling variants). Used 181,467 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag. Model: [http://www.w3.org/2004/02/skos/core#altLabel](http://www.w3.org/2004/02/skos/core#altLabel)
- `skosxl:altLabel[array]`: An alternative label of the concept, as a reified skosxl:Label resource. Used 181,467 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:&lt;label id&gt;). Model: [http://www.w3.org/2008/05/skos-xl#altLabel](http://www.w3.org/2008/05/skos-xl#altLabel)
- `broader[array]`: Relates a concept to a concept that is more general in meaning. Used 42,549 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://www.w3.org/2004/02/skos/core#broader](http://www.w3.org/2004/02/skos/core#broader)
- `narrower[array]`: Relates a concept to a concept that is more specific in meaning. Used 42,549 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://www.w3.org/2004/02/skos/core#narrower](http://www.w3.org/2004/02/skos/core#narrower)
- `modified[string]`: Date on which the resource was last changed (xsd:dateTime as published; some values have no timezone). Used 42,100 times on 42,100 AGROVOC concepts (release 2026-11-05). Model: [http://purl.org/dc/terms/modified](http://purl.org/dc/terms/modified)
- `inScheme[array]`: Relates a resource to a concept scheme in which it is included. Used 42,100 times on 42,100 AGROVOC concepts (release 2026-11-05). Target is the AGROVOC ConceptScheme entity (urn:ngsi-ld:ConceptScheme:agrovoc). Model: [http://www.w3.org/2004/02/skos/core#inScheme](http://www.w3.org/2004/02/skos/core#inScheme)
- `created[string]`: Date of creation of the resource (xsd:dateTime as published; some values have no timezone). Used 42,099 times on 42,100 AGROVOC concepts (release 2026-11-05). Model: [http://purl.org/dc/terms/created](http://purl.org/dc/terms/created)
- `exactMatch[array]`: Links two concepts in different schemes that can be used interchangeably. Used 37,043 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are IRIs outside AGROVOC (other thesauri, images), kept as published. Model: [http://www.w3.org/2004/02/skos/core#exactMatch](http://www.w3.org/2004/02/skos/core#exactMatch)
- `definition[array]`: A statement or formal explanation of the meaning of a concept. Used 26,675 times on 42,100 AGROVOC concepts (release 2026-11-05). AGROVOC reifies each definition as a resource (xDef_...) with rdf:value, a source and timestamps; it is flattened here into one object per definition. Model: [http://www.w3.org/2004/02/skos/core#definition](http://www.w3.org/2004/02/skos/core#definition)
- `scopeNote[object]`: A note that helps to clarify the meaning and/or the use of a concept. Used 17,470 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag. Model: [http://www.w3.org/2004/02/skos/core#scopeNote](http://www.w3.org/2004/02/skos/core#scopeNote)
- `closeMatch[array]`: Links two concepts in different schemes that are sufficiently similar to be used interchangeably in some applications. Used 13,948 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are IRIs outside AGROVOC (other thesauri, images), kept as published. Model: [http://www.w3.org/2004/02/skos/core#closeMatch](http://www.w3.org/2004/02/skos/core#closeMatch)
- `related[array]`: Relates a concept to a concept with which there is an associative semantic relationship. Used 13,070 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://www.w3.org/2004/02/skos/core#related](http://www.w3.org/2004/02/skos/core#related)
- `editorialNote[object]`: A note for an editor, translator or maintainer of the vocabulary. Used 12,339 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag. Model: [http://www.w3.org/2004/02/skos/core#editorialNote](http://www.w3.org/2004/02/skos/core#editorialNote)
- `hasTaxonomicRank[array]`: Agrontology 'Has taxonomic rank'. X &lt;has taxonomic rank&gt; Y. Describes taxonomic rank Y of organism X. “Spodoptera frugiperda” &lt;has taxonomic rank&gt; “species (taxa)”. Used 9,315 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasTaxonomicRank](http://aims.fao.org/aos/agrontology#hasTaxonomicRank)
- `isTaxonomicRankOf[array]`: Agrontology 'Is taxonomic rank of'. Y &lt;is taxonomic rank of&gt; X. Describes taxonomic rank Y of organism X. E.g. “species (taxa)” &lt;is taxonomic rank of&gt; “Spodoptera frugiperda”. Used 9,315 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isTaxonomicRankOf](http://aims.fao.org/aos/agrontology#isTaxonomicRankOf)
- `hiddenLabel[object]`: A lexical label for a resource that should be hidden when generating visual displays, but accessible to free-text search (e.g. misspellings). Used 5,665 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag. Model: [http://www.w3.org/2004/02/skos/core#hiddenLabel](http://www.w3.org/2004/02/skos/core#hiddenLabel)
- `skosxl:hiddenLabel[array]`: A hidden label of the concept, as a reified skosxl:Label resource. Used 5,665 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:&lt;label id&gt;). Model: [http://www.w3.org/2008/05/skos-xl#hiddenLabel](http://www.w3.org/2008/05/skos-xl#hiddenLabel)
- `includes[array]`: Agrontology 'Includes'. X &lt;includes&gt; Y. X is an entity that includes the element Y. For example: “animal husbandry methods” &lt;includes&gt; ”dehorning”, “water analysis” &lt;includes&gt; ”microbiological analysis”. Used 3,536 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#includes](http://aims.fao.org/aos/agrontology#includes)
- `isIncludedIn[array]`: Agrontology 'Is included in'. Y &lt;is included in&gt;X. X is an entity that includes the element Y. For example: dehorning” &lt;included in&gt; ”animal husbandry methods”, “microbiological analysis &lt;included in&gt; “water analysis” Used 3,536 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isIncludedIn](http://aims.fao.org/aos/agrontology#isIncludedIn)
- `isUseOf[array]`: Agrontology 'Is use of'. Y &lt;is use of&gt; X. For example, sweeteners &lt;is use of&gt; 'sorbitol, fuels &lt;is use of&gt; ethanol. Used 2,666 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isUseOf](http://aims.fao.org/aos/agrontology#isUseOf)
- `isUsedAs[array]`: Agrontology 'Is used as'. X &lt;is used as&gt; Y. E.g. sorbitol &lt;is used as&gt; sweetener; ethanol &lt;is used as&gt; fuel. Used 2,666 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isUsedAs](http://aims.fao.org/aos/agrontology#isUsedAs)
- `affects[array]`: Agrontology 'Affects'. X &lt;affects&gt; Y. Action of agent X changes the state or location of Y. E.g. water depletion &lt;affects&gt; groundwater table, mechanical damage &lt;affects&gt; “transporting quality”. Do not use for diseases or disorders; for those, use &lt;afflicts/is afflicted by&gt;. Used 2,506 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#affects](http://aims.fao.org/aos/agrontology#affects)
- `isAffectedBy[array]`: Agrontology 'Is affected by'. Y &lt;is affected by&gt; X. An object Y changes state or location because of an action of an agent X. E.g. trees &lt;is affected by&gt; arboricides, transporting quality &lt;is affected by&gt; mechanical damage. Do not use for diseases or disorders; for those, use &lt;afflicts/is afflicted by&gt;. Used 2,506 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isAffectedBy](http://aims.fao.org/aos/agrontology#isAffectedBy)
- `isPartOfSubvocabulary[array]`: Agrontology 'Is part of subvocabulary'. Used 1,967 times on 42,100 AGROVOC concepts (release 2026-11-05). Model: [http://aims.fao.org/aos/agrontology#isPartOfSubvocabulary](http://aims.fao.org/aos/agrontology#isPartOfSubvocabulary)
- `hasPathogen[array]`: Agrontology 'Has pathogen'. X &lt;has pathogen&gt; Y. Organism X has pathogen Y. Pathogens are pathogenic microorganism such as viruses, bacteria and fungi. E.g. Olea europaea &lt;has pathogen&gt; Xylella fastidiosa. Used 1,397 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasPathogen](http://aims.fao.org/aos/agrontology#hasPathogen)
- `isPathogenOf[array]`: Agrontology 'Is pathogen of'. Y &lt;is pathogen of&gt; X . Y is pathogen of organism X. E.g. Xylella fastidiosa &lt;is pathogen of&gt; Olea europaea. Used 1,397 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isPathogenOf](http://aims.fao.org/aos/agrontology#isPathogenOf)
- `isUsedIn[array]`: Agrontology 'Is used in'. X &lt;is used in&gt; Y. X is habitually used in Y, it is normal to use X in the practice of Y. E.g. “pheromones” &lt;is used in&gt; “pheromone traps”, “trains” &lt;is used in&gt; “rail transport”. Used 1,384 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isUsedIn](http://aims.fao.org/aos/agrontology#isUsedIn)
- `makeUseOf[array]`: Agrontology 'Make use of'. Y &lt;make use of&gt; X. Activity Y makes use of process or input X. E.g. “navigation” &lt;make use of&gt; ”navigational aids”, “precision agriculture” &lt;make use of&gt; ”geographical information systems”, “rail transport” &lt;make use of&gt; “trains”. Used 1,384 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#makeUseOf](http://aims.fao.org/aos/agrontology#makeUseOf)
- `hasComponent[array]`: Agrontology 'Has component'. Y &lt;has component&gt; X. An object X that is a part of a whole Y and also has an existence independently from Y. E.g. trees &lt;has component&gt; leaves, vehicle systems &lt;has component&gt; engines. Used 781 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasComponent](http://aims.fao.org/aos/agrontology#hasComponent)
- `isComponentOf[array]`: Agrontology 'Is component of'. X &lt;is component of&gt; Y. An object X that is a part of a whole Y, also has an existence independently from Y. E.g. leaves &lt;is component of&gt; trees, engines &lt;is component of&gt; vehicle systems. Used 781 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isComponentOf](http://aims.fao.org/aos/agrontology#isComponentOf)
- `hasObjectOfActivity[array]`: Agrontology 'Has object of activity'. X &lt;has object of activity&gt; Y. Activity X focuses on Y. E.g. “shearing” &lt;has object of activity&gt; “wool”, “ratification” &lt;has object of activity&gt; “treaties”. Used 760 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasObjectOfActivity](http://aims.fao.org/aos/agrontology#hasObjectOfActivity)
- `isObjectOfActivity[array]`: Agrontology 'Is object of activity'. Y &lt;is object of activity&gt; X. Y is the focus of activity X. E.g. “wool” &lt;is object of activity&gt; shearing”, “treaties &lt;is object of activity&gt; “ratification”. Used 760 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isObjectOfActivity](http://aims.fao.org/aos/agrontology#isObjectOfActivity)
- `causes[array]`: Agrontology 'Causes'. X &lt;causes&gt; Y. Agent X (animate or inanimate) brings about a result Y. E.g. prions &lt;causes&gt; spongiform encephalopathy, soil moisture deficit &lt;causes&gt; wilting. Used 757 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#causes](http://aims.fao.org/aos/agrontology#causes)
- `isCausedBy[array]`: Agrontology 'Is caused by'. Y &lt;is caused by&gt; X. A result Y occurred because of an agent X (animate or inanimate). E.g. spongiform encephalopathy &lt;is caused by&gt; “prions”, soil moisture deficit” &lt;is caused by&gt; wilting. Used 757 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isCausedBy](http://aims.fao.org/aos/agrontology#isCausedBy)
- `isProducedBy[array]`: Agrontology 'Is produced by'. X &lt;is produced by&gt; Y. Restrict use to natural processes (such as fruits growing on plants, eggs, milk) - but also chemical processes. E.g. “honey” &lt;is produced by&gt; “honey bees”, “potatoes” &lt;is produced by&gt; “Solanum tuberosum. However, “cheese-making” &lt;has product&gt;” cheese”. Used 674 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isProducedBy](http://aims.fao.org/aos/agrontology#isProducedBy)
- `produces[array]`: Agrontology 'Produces'. Y &lt;produces&gt; X. E.g. “honey bees” &lt;produces&gt;“honey”, “Solanum tuberosum” &lt;produces&gt; potatoes. However, “cheese-making” &lt;has product&gt;”cheese”. Used 674 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#produces](http://aims.fao.org/aos/agrontology#produces)
- `historyNote[object]`: A note about the past state/use/meaning of a concept. Used 532 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag. Model: [http://www.w3.org/2004/02/skos/core#historyNote](http://www.w3.org/2004/02/skos/core#historyNote)
- `isSpatiallyIncludedIn[array]`: Agrontology 'Is spatially included in'. Y &lt;is spatially included in&gt; X. Spatial region Y is an inalienable spatial part of spatial region X. E.g. African inland waters &lt;is spatially included in&gt; Africa, Peru &lt;is spatially included in&gt; Andean region. Used 529 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isSpatiallyIncludedIn](http://aims.fao.org/aos/agrontology#isSpatiallyIncludedIn)
- `spatiallyIncludes[array]`: Agrontology 'Spatially includes'. X &lt;spatially includes&gt; Y. Region X spatially includes as inalienable part the spatial region Y. E.g. Africa &lt;spatially includes&gt; African inland waters, Andean region &lt;spatially includes&gt; Peru. Used 529 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#spatiallyIncludes](http://aims.fao.org/aos/agrontology#spatiallyIncludes)
- `hasMember[array]`: Agrontology 'Has member'. Y &lt;has member&gt; X. A social or political group Y consists of one or more subsidiary social or political units (group or individual) X. E.g. Francophone Africa &lt;has member&gt; Benin, bee colonies &lt;has member&gt; worker bees. Limit use to geographical or socio-political units. Do not use for grouping organisms by use, climate, or taxonomic rank. Use &lt;includes&gt; / &lt;included in&gt; if describing spatial or temporal relation, if more loose than &lt;has part/is part of&gt;. Used 509 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasMember](http://aims.fao.org/aos/agrontology#hasMember)
- `isMemberOf[array]`: Agrontology 'Is member of'. X &lt;isMemberOf&gt; Y. A social or political unit (group or individual) X belongs to a social or political group Y. E.g. cow &lt;isMemberOf&gt; herd; Algeria, Benin, Burkina Faso, etc. &lt;isMemberOf&gt; Francophone Africa. Used 509 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isMemberOf](http://aims.fao.org/aos/agrontology#isMemberOf)
- `isProcessFor[array]`: Agrontology 'Is process for'. Y &lt;is process for&gt; X. One or more actions, activities, methods Y that produce a change or development for X. E.g. ”sterilization” &lt;is process for&gt; “sterile insect release”, “alcoholic fermentation” &lt;is process for&gt; “winemaking”. Used 500 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isProcessFor](http://aims.fao.org/aos/agrontology#isProcessFor)
- `usesProcess[array]`: Agrontology 'Uses process'. X &lt;uses process&gt; Y. X uses one or more actions, activities, methods Y as a process. E.g. “winter crops” &lt;uses process&gt; “vernalization”, “canning” &lt;uses process&gt; “sterilizing”. Used 500 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#usesProcess](http://aims.fao.org/aos/agrontology#usesProcess)
- `hasProperty[array]`: Agrontology 'Has property'. X &lt;has property&gt; Y. A property might be a quality or trait. E.g. “seed” &lt;has property&gt; “seed size, “medicinal plants” &lt;has property&gt; “medicinal properties”. Used 335 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasProperty](http://aims.fao.org/aos/agrontology#hasProperty)
- `isPropertyOf[array]`: Agrontology 'Is property of'. Y &lt;is property of&gt; X. A property might be a quality or trait. E.g. “seed viability” &lt;is property of&gt; “seed”, “medicinal properties” &lt;is property of&gt; “medicinal plants”. Used 335 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isPropertyOf](http://aims.fao.org/aos/agrontology#isPropertyOf)
- `isDerivedFrom[array]`: Agrontology 'Is derived from'. X &lt;is derived from&gt; Y. A substance or product X obtained exclusively from source Y without any additional substance or product. E.g. “almond oil” &lt;is derived from&gt; “almonds”, “orange juice” &lt;is derived from&gt; “sweet oranges”. Use to relate an organism with a derived product: “mutton” &lt;is derived from&gt; “sheep”. Used 285 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isDerivedFrom](http://aims.fao.org/aos/agrontology#isDerivedFrom)
- `isSourceOf[array]`: Agrontology 'Is source of'. Y &lt;is source of&gt; X. E.g. “almonds &lt;is source of&gt; “almond oil”, “sweet oranges”&lt;is source of&gt; “orange juice. Use to relate an organism with a derived product: “sheep” &lt;is source of&gt; “mutton”. Used 285 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isSourceOf](http://aims.fao.org/aos/agrontology#isSourceOf)
- `m49Code[string]`: Agrontology 'M49 code'. UN M49 or the Standard Country or Area Codes for Statistical Use (Series M, No. 49) is a standard for area codes used by the United Nations for statistical purposes, developed and maintained by the United Nations Statistics Division. Used 283 times on 42,100 AGROVOC concepts (release 2026-11-05). Model: [http://aims.fao.org/aos/agrontology#m49Code](http://aims.fao.org/aos/agrontology#m49Code)
- `isStudiedBy[array]`: Agrontology 'Is studied by'. X &lt;is studied by&gt; Y. Concept X is studied by field, science or group Y. E.g. “palaeontology”&lt;is studied by&gt; palaeontologists”, “working conditions” &lt;is studied by&gt; “ergonomics”. Used 270 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isStudiedBy](http://aims.fao.org/aos/agrontology#isStudiedBy)
- `study[array]`: Agrontology 'Study'. Y &lt;study&gt; X. Field, science or group Y studies concept X. E.g. “sedimentology” &lt;study&gt; “sediment”, “wood anatomy” &lt;study&gt; “heartwood”. Used 270 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#study](http://aims.fao.org/aos/agrontology#study)
- `broadMatch[array]`: States a hierarchical mapping link to a more general concept in another scheme. Used 261 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are IRIs outside AGROVOC (other thesauri, images), kept as published. Model: [http://www.w3.org/2004/02/skos/core#broadMatch](http://www.w3.org/2004/02/skos/core#broadMatch)
- `hasCodeISO3Country[string]`: Agrontology 'Has ISO 3 country code'. The International Standard for country codes and codes for their subdivisions. Alpha-3 code – a three-letter code that represents a country name, which is usually more closely related to the country name Used 220 times on 42,100 AGROVOC concepts (release 2026-11-05). Model: [http://aims.fao.org/aos/agrontology#hasCodeISO3Country](http://aims.fao.org/aos/agrontology#hasCodeISO3Country)
- `compose[array]`: Agrontology 'Compose'. Y &lt;compose&gt; X. Y is the material or substance of which X is composed. E.g. “microbial flora” &lt;compose&gt; soil flora, “volcanic materials” &lt;compose&gt; tuff. Used 207 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#compose](http://aims.fao.org/aos/agrontology#compose)
- `isComposedOf[array]`: Agrontology 'Is composed of'. X &lt;is composed of&gt; Y. X is composed of material or substance Y . E.g. “soil flora” &lt;is composed of&gt; “microbial flora”, “tuff”&lt;is composed of&gt; “volcanic materials”. Used 207 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isComposedOf](http://aims.fao.org/aos/agrontology#isComposedOf)
- `hasDisease[array]`: Agrontology 'Has disease'. X &lt;has disease&gt; Y. Organism X can have disease Y. E.g. “Sorghum” &lt;has disease&gt; “loose smut of sorghum”, honey bees &lt;has disease&gt; varroosis. Organism to disease relationship. Used 178 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasDisease](http://aims.fao.org/aos/agrontology#hasDisease)
- `isDiseaseFor[array]`: Agrontology 'Is disease for'. Y &lt;is disease for&gt; X. Disease Y is disease of organism X. E.g. “loose smut of sorghum”&lt;is disease for&gt; “Sorghum, varroosis &lt;is disease for&gt; honey bees. Disease to organism relationship. Used 178 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isDiseaseFor](http://aims.fao.org/aos/agrontology#isDiseaseFor)
- `hasCommonNameConcept[array]`: Agrontology 'Has common name concept'. Y &lt;has common name concept&gt; X. Y is a scientifically defined concept for an organism or a group of organisms with scientific name as labels, having a specific taxonomic rank. Apis mellifera” &lt;has common name concept&gt; “honey bees”. Use at concept level when common name and scientific name are separate concepts. For label-to-label relationship for use within a concept, use &lt;has scientific name / scientific name of&gt;. Used 175 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasCommonNameConcept](http://aims.fao.org/aos/agrontology#hasCommonNameConcept)
- `hasTaxonomicConcept[array]`: Agrontology 'Has taxonomic concept'. X &lt;has taxonomic concept&gt; Y. X is a common name concept for an organism or organism group. Y is the scientifically defined concept name for the same organism or a group of organisms, having a specific taxonomic rank. E.g. “honey bees” &lt;has taxonomic concept&gt; ”Apis mellifera”. Use at concept level when common name and scientific name are separate concepts. For label-to-label relationship for use within a concept, use &lt;has scientific name / scientific name of&gt;. Used 175 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasTaxonomicConcept](http://aims.fao.org/aos/agrontology#hasTaxonomicConcept)
- `hasGoalOrProcess[array]`: Agrontology 'Has goal or process'. X &lt;has goal or process&gt; Y. X has intended goal or process Y. E.g. “veterinary services” &lt;has goal or process&gt; “animal health”, “coppicing” &lt;has goal or process&gt; “natural regeneration”. Used 145 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasGoalOrProcess](http://aims.fao.org/aos/agrontology#hasGoalOrProcess)
- `isAchievedByMeansOf[array]`: Agrontology 'Is achieved by means of'. Y &lt;is achieved by means of&gt; X. Y is an objective or process used by X, without Y necessarily being part of X. E.g. “mating disruption” &lt;is achieved by means of&gt; “pheromone analogues”, “decision making” &lt;is achieved by means of&gt; “decision support systems”. Used 145 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isAchievedByMeansOf](http://aims.fao.org/aos/agrontology#isAchievedByMeansOf)
- `isMadeFrom[array]`: Agrontology 'Is made from'. X &lt;is made from&gt; Y. Product X is mainly made from substance or a product Y. E.g. sheep cheese &lt;is made from&gt; ewe milk, concrete &lt;is made from&gt; cement, bacon &lt;is made from&gt; pork. Stronger processing element than &lt;is source of&gt;. Used 131 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isMadeFrom](http://aims.fao.org/aos/agrontology#isMadeFrom)
- `isUsedToMake[array]`: Agrontology 'Is used to make'. Y &lt;is used to make&gt; X. A substance or a product Y is used to make product X. E.g. ewe milk &lt;is used to make&gt; sheep cheese, cement &lt;is used to make&gt; concrete, pork &lt;is used to make&gt; bacon. Stronger processing element than &lt;is source of&gt;. Used 131 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isUsedToMake](http://aims.fao.org/aos/agrontology#isUsedToMake)
- `hasProduct[array]`: Agrontology 'Has product'. X &lt;has product&gt; Y. X is the source of product Y, with a processing element. E.g. “logging”&lt;has product&gt; “logging wastes”, “Spain” &lt;has product&gt; “sherry”. Used 102 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasProduct](http://aims.fao.org/aos/agrontology#hasProduct)
- `productOf[array]`: Agrontology 'Product of'. Y &lt;product of&gt; X, with a processing element. Y is produced or manufactured as a result or consequence of X. E.g. “logging wastes” &lt;product of&gt; “logging”. However, “honey” &lt;is produced by&gt; “honey bees”. Used 102 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#productOf](http://aims.fao.org/aos/agrontology#productOf)
- `afflicts[array]`: Agrontology 'Afflicts'. X &lt;afflicts&gt; Y. The disease or disorder X could have negative effects in Y, such as adversely affect the health of an organism or body part Y. E.g. endocrine diseases &lt;afflicts&gt; endocrine glands, “glossitis” &lt;afflicts&gt; “tongue”. Used 97 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#afflicts](http://aims.fao.org/aos/agrontology#afflicts)
- `isAfflictedBy[array]`: Agrontology 'Is afflicted by'. Y &lt;is Afflicted By&gt; X. The health or wellbeing of an organism part Y could adversely be affected by the disease X. E.g. endocrine glands &lt;is Afflicted By&gt; endocrine diseases, “tongue” &lt;is Afflicted By&gt; “glossitis”. Used 97 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isAfflictedBy](http://aims.fao.org/aos/agrontology#isAfflictedBy)
- `narrowMatch[array]`: States a hierarchical mapping link to a more specific concept in another scheme. Used 72 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are IRIs outside AGROVOC (other thesauri, images), kept as published. Model: [http://www.w3.org/2004/02/skos/core#narrowMatch](http://www.w3.org/2004/02/skos/core#narrowMatch)
- `isMeasuredBy[array]`: Agrontology 'Is measured by'. X &lt;is measured by&gt; Y. A quantitative property of X is measured by Y. For example: “temperature” &lt;is measured by&gt; “thermometers”, “social change” &lt;is measured by&gt; “social indicators. Used 67 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isMeasuredBy](http://aims.fao.org/aos/agrontology#isMeasuredBy)
- `measures[array]`: Agrontology 'Measures'. Y &lt;measures&gt; X. Y is used to measure a quantitative property of X. For example: “thermometers” &lt;measures&gt; “temperature”, “social indicators” &lt;measures&gt; ”social change”. Used 67 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#measures](http://aims.fao.org/aos/agrontology#measures)
- `depiction[array]`: An image that depicts the concept. Used 59 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are IRIs outside AGROVOC (other thesauri, images), kept as published. Model: [http://xmlns.com/foaf/0.1/depiction](http://xmlns.com/foaf/0.1/depiction)
- `hasPest[array]`: Agrontology 'Has pest'. Y &lt;has pest&gt; X. An organism Y in which the pest X causes harm. Pests are insects, nematodes and rodents that cause damage. E.g. Apis mellifera &lt;has pest&gt; Varroa destructor, Olea europaea &lt;has pest&gt; Bactrocera oleae. Used 57 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasPest](http://aims.fao.org/aos/agrontology#hasPest)
- `pestOf[array]`: Agrontology 'Is a pest of'. X &lt;pest of&gt; Y. Pest X causes harm to organism Y. E.g. Varroa destructor &lt;pest of&gt; Apis mellifera. Used 57 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#pestOf](http://aims.fao.org/aos/agrontology#pestOf)
- `hasType[array]`: Agrontology 'Has type'. X &lt;has type&gt; Y. Concept X has types Y. &lt;type of&gt; is broader and quite similar to &lt;skos:broader&gt;, but it is not exclusive. E.g. “horse gaits” &lt;has type&gt; “gallop”, but also elephants and camels can gallop. Used 38 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasType](http://aims.fao.org/aos/agrontology#hasType)
- `typeOf[array]`: Agrontology 'Type of'. Y &lt;type of&gt; X. Concept Y is a type of X. &lt;type of&gt; is broader and quite similar to &lt;skos:broader&gt;, but it is not exclusive. E.g. “gallop” &lt;type of&gt; “horse gaits”, but also elephants and camels can gallop. Used 38 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#typeOf](http://aims.fao.org/aos/agrontology#typeOf)
- `hasPart[array]`: Agrontology 'Has part'. X &lt;has part&gt; Y. A composite entity X that can be identified as being composed of one or more parts, between which Y. E.g. “stems” &lt;has part&gt; “cortex”, “roots” &lt;has part&gt;“root nodules”. Use this relationship when none of the other lower partitive relations (&lt;has component&gt;, &lt;is composed of&gt;, &lt;member&gt;) apply. Used 37 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasPart](http://aims.fao.org/aos/agrontology#hasPart)
- `isPartOf[array]`: Agrontology 'Is part of'. Y &lt;is part of&gt; X. X is composed of one or more parts, where Y is one part. E.g. “cortex” &lt;is part of&gt; “stems”, “root nodules” &lt;is part of&gt; “roots. Use this relationship when none of the other lower partitive relations (&lt;is composed of&gt;, &lt;has member&gt;) apply. Used 37 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isPartOf](http://aims.fao.org/aos/agrontology#isPartOf)
- `note[object]`: A general note, for any purpose. Used 30 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag. Model: [http://www.w3.org/2004/02/skos/core#note](http://www.w3.org/2004/02/skos/core#note)
- `hasSymptom[array]`: Agrontology 'Has symptom'. X &lt;has symptom&gt; Y. A disease or disorder X presents disease characteristic Y in an organism. E.g. malnutrition &lt;has symptom&gt; thinness, septicaemia &lt;has symptom&gt; septic shock. Used 29 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasSymptom](http://aims.fao.org/aos/agrontology#hasSymptom)
- `indicates[array]`: Agrontology 'Indicates'. Y &lt;indicates&gt; X. A disease or disorder characteristic Y in an organism indicates disease X. E.g. septic shock &lt;indicates&gt; septicaemia. Use only for symptoms of diseases and disorders, not for measurements. Used 29 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#indicates](http://aims.fao.org/aos/agrontology#indicates)
- `isPreventedBy[array]`: Agrontology 'Is prevented by'. X &lt;is prevented by&gt; Y. X can be reduced, interrupted or prevented by Y. E.g. disease transmission &lt;is prevented by&gt; hand hygiene, occupational hazards &lt;is prevented by&gt; safety at work. Used 28 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isPreventedBy](http://aims.fao.org/aos/agrontology#isPreventedBy)
- `prevents[array]`: Agrontology 'Prevents'. Y &lt;prevents&gt; X. Y is an element which prevents, interrupts or reduces harm or damage X. E.g. “hand hygiene” &lt;prevents&gt; “disease transmission”, “safety at work”&lt;prevents&gt; “occupational hazards”. Used 28 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#prevents](http://aims.fao.org/aos/agrontology#prevents)
- `topConceptOf[array]`: Relates a concept to the concept scheme that it is a top level concept of. Used 25 times on 42,100 AGROVOC concepts (release 2026-11-05). Target is the AGROVOC ConceptScheme entity (urn:ngsi-ld:ConceptScheme:agrovoc). Model: [http://www.w3.org/2004/02/skos/core#topConceptOf](http://www.w3.org/2004/02/skos/core#topConceptOf)
- `surroundedBy[array]`: Agrontology 'Surrounded by'. X &lt;surrounded by&gt; Y. The object X is physically surrounded by object Y. E.g. “pupae” &lt;surrounded by&gt; “cocoons“, endosperm” &lt;surrounded by&gt; “aleurone cells. Use only for the terms that are physically immediately adjacent to each other. For geography use &lt;is spatially included in&gt;. Used 20 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#surroundedBy](http://aims.fao.org/aos/agrontology#surroundedBy)
- `surrounds[array]`: Agrontology 'Surrounds'. Y &lt;surrounds&gt; X. The object Y is physically surrounding object X. E.g. “cocoons” &lt;surrounds&gt; “pupae“, aleurone cells” &lt;surrounds&gt; “endosperm. Use only for the terms that are physically immediately adjacent to each other. For geography use &lt;spatially Includes&gt;. Used 20 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#surrounds](http://aims.fao.org/aos/agrontology#surrounds)
- `relatedMatch[array]`: States an associative mapping link to a concept in another scheme. Used 13 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are IRIs outside AGROVOC (other thesauri, images), kept as published. Model: [http://www.w3.org/2004/02/skos/core#relatedMatch](http://www.w3.org/2004/02/skos/core#relatedMatch)
- `hasHost[array]`: Agrontology 'Has vector or host'. X &lt;has vector or host&gt; Y. X has organism host or vector Y. E.g. “Plasmodium” &lt;has host&gt; ”Anopheles”. Used 9 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#hasHost](http://aims.fao.org/aos/agrontology#hasHost)
- `isHostFor[array]`: Agrontology 'Is vector or host for'. Y &lt;Is vector or host for&gt; X. Organism Y is host or vector for X. E.g. “Anopheles” &lt;is vector or host for&gt; ”Plasmodium”. Used 9 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://aims.fao.org/aos/agrontology#isHostFor](http://aims.fao.org/aos/agrontology#isHostFor)
- `isReplacedBy[array]`: A related resource that supplants, displaces or supersedes the described resource. Used 3 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_&lt;code&gt;). Model: [http://purl.org/dc/terms/isReplacedBy](http://purl.org/dc/terms/isReplacedBy)
- `example[object]`: An example of the use of a concept. Used 3 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag. Model: [http://www.w3.org/2004/02/skos/core#example](http://www.w3.org/2004/02/skos/core#example)
- `deprecated[boolean]`: True if the resource is deprecated. Used 1 times on 42,100 AGROVOC concepts (release 2026-11-05). Model: [http://www.w3.org/2002/07/owl#deprecated](http://www.w3.org/2002/07/owl#deprecated)
- `changeNote[object]`: A note about a modification to a concept or label. Used 1 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag. Model: [http://www.w3.org/2004/02/skos/core#changeNote](http://www.w3.org/2004/02/skos/core#changeNote)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `inScheme`
- `prefLabel`
- `skosxl:prefLabel`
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
Concept:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Concept:<AGROVOC local id> (e.g. c_8373, xl_en_1299522993458, agrovoc).'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Concept
      description: NGSI-LD Entity type. It must be equal to 'Concept'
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
    prefLabel:
      type: object
      propertyNames:
        pattern: ^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$
      additionalProperties:
        type: string
      description: 'The preferred lexical label for a resource, in a given language. Used 1,078,886 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: one string per BCP 47 language tag (can be exchanged as an NGSI-LD LanguageProperty).'
      x-ngsi:
        type: Property
        model: http://www.w3.org/2004/02/skos/core#prefLabel
    skosxl:prefLabel:
      type: array
      items:
        type: string
        format: uri
      description: The preferred label of the concept, as a reified skosxl:Label resource (one per language). Used 1,078,886 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:<label id>).
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2008/05/skos-xl#prefLabel
    altLabel:
      type: object
      propertyNames:
        pattern: ^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$
      additionalProperties:
        type: array
        items:
          type: string
      description: 'An alternative lexical label for a resource (synonyms, near-synonyms, abbreviations, acronyms, spelling variants). Used 181,467 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag.'
      x-ngsi:
        type: Property
        model: http://www.w3.org/2004/02/skos/core#altLabel
    skosxl:altLabel:
      type: array
      items:
        type: string
        format: uri
      description: An alternative label of the concept, as a reified skosxl:Label resource. Used 181,467 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:<label id>).
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2008/05/skos-xl#altLabel
    broader:
      type: array
      items:
        type: string
        format: uri
      description: Relates a concept to a concept that is more general in meaning. Used 42,549 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2004/02/skos/core#broader
    narrower:
      type: array
      items:
        type: string
        format: uri
      description: Relates a concept to a concept that is more specific in meaning. Used 42,549 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2004/02/skos/core#narrower
    modified:
      type: string
      pattern: ^-?\d{4,}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})?$
      description: Date on which the resource was last changed (xsd:dateTime as published; some values have no timezone). Used 42,100 times on 42,100 AGROVOC concepts (release 2026-11-05).
      x-ngsi:
        type: Property
        model: http://purl.org/dc/terms/modified
    inScheme:
      type: array
      items:
        type: string
        format: uri
      description: Relates a resource to a concept scheme in which it is included. Used 42,100 times on 42,100 AGROVOC concepts (release 2026-11-05). Target is the AGROVOC ConceptScheme entity (urn:ngsi-ld:ConceptScheme:agrovoc).
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2004/02/skos/core#inScheme
    created:
      type: string
      pattern: ^-?\d{4,}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})?$
      description: Date of creation of the resource (xsd:dateTime as published; some values have no timezone). Used 42,099 times on 42,100 AGROVOC concepts (release 2026-11-05).
      x-ngsi:
        type: Property
        model: http://purl.org/dc/terms/created
    exactMatch:
      type: array
      items:
        type: string
        format: uri
      description: Links two concepts in different schemes that can be used interchangeably. Used 37,043 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are IRIs outside AGROVOC (other thesauri, images), kept as published.
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2004/02/skos/core#exactMatch
    definition:
      type: array
      description: A statement or formal explanation of the meaning of a concept. Used 26,675 times on 42,100 AGROVOC concepts (release 2026-11-05). AGROVOC reifies each definition as a resource (xDef_...) with rdf:value, a source and timestamps; it is flattened here into one object per definition.
      x-ngsi:
        type: Property
        model: http://www.w3.org/2004/02/skos/core#definition
      items:
        type: object
        required:
        - value
        - language
        properties:
          value:
            type: string
            description: The definition text (rdf:value).
          language:
            type: string
            pattern: ^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$
            description: 'Language tag of the rdf:value literal. Not an RDF property: the tag is carried by the literal in the source.'
          hasSource:
            type: string
            description: Free-text source of the definition (VocBench vb:hasSource).
          source:
            type: string
            format: uri
            description: IRI of the source of the definition (dct:source).
          created:
            type: string
            pattern: ^-?\d{4,}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})?$
            description: dct:created of the definition.
          modified:
            type: string
            pattern: ^-?\d{4,}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:\d{2})?$
            description: dct:modified of the definition.
    scopeNote:
      type: object
      propertyNames:
        pattern: ^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$
      additionalProperties:
        type: array
        items:
          type: string
      description: 'A note that helps to clarify the meaning and/or the use of a concept. Used 17,470 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag.'
      x-ngsi:
        type: Property
        model: http://www.w3.org/2004/02/skos/core#scopeNote
    closeMatch:
      type: array
      items:
        type: string
        format: uri
      description: Links two concepts in different schemes that are sufficiently similar to be used interchangeably in some applications. Used 13,948 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are IRIs outside AGROVOC (other thesauri, images), kept as published.
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2004/02/skos/core#closeMatch
    related:
      type: array
      items:
        type: string
        format: uri
      description: Relates a concept to a concept with which there is an associative semantic relationship. Used 13,070 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2004/02/skos/core#related
    editorialNote:
      type: object
      propertyNames:
        pattern: ^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$
      additionalProperties:
        type: array
        items:
          type: string
      description: 'A note for an editor, translator or maintainer of the vocabulary. Used 12,339 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag.'
      x-ngsi:
        type: Property
        model: http://www.w3.org/2004/02/skos/core#editorialNote
    hasTaxonomicRank:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has taxonomic rank'. X <has taxonomic rank> Y. Describes taxonomic rank Y of organism X. “Spodoptera frugiperda” <has taxonomic rank> “species (taxa)”. Used 9,315 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasTaxonomicRank
    isTaxonomicRankOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is taxonomic rank of'. Y <is taxonomic rank of> X. Describes taxonomic rank Y of organism X. E.g. “species (taxa)” <is taxonomic rank of> “Spodoptera frugiperda”. Used 9,315 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isTaxonomicRankOf
    hiddenLabel:
      type: object
      propertyNames:
        pattern: ^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$
      additionalProperties:
        type: array
        items:
          type: string
      description: 'A lexical label for a resource that should be hidden when generating visual displays, but accessible to free-text search (e.g. misspellings). Used 5,665 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag.'
      x-ngsi:
        type: Property
        model: http://www.w3.org/2004/02/skos/core#hiddenLabel
    skosxl:hiddenLabel:
      type: array
      items:
        type: string
        format: uri
      description: A hidden label of the concept, as a reified skosxl:Label resource. Used 5,665 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Label entities (urn:ngsi-ld:Label:<label id>).
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2008/05/skos-xl#hiddenLabel
    includes:
      type: array
      items:
        type: string
        format: uri
      description: 'Agrontology ''Includes''. X <includes> Y. X is an entity that includes the element Y. For example: “animal husbandry methods” <includes> ”dehorning”, “water analysis” <includes> ”microbiological analysis”. Used 3,536 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).'
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#includes
    isIncludedIn:
      type: array
      items:
        type: string
        format: uri
      description: 'Agrontology ''Is included in''. Y <is included in>X. X is an entity that includes the element Y. For example: dehorning” <included in> ”animal husbandry methods”, “microbiological analysis <included in> “water analysis” Used 3,536 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).'
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isIncludedIn
    isUseOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is use of'. Y <is use of> X. For example, sweeteners <is use of> 'sorbitol, fuels <is use of> ethanol. Used 2,666 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isUseOf
    isUsedAs:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is used as'. X <is used as> Y. E.g. sorbitol <is used as> sweetener; ethanol <is used as> fuel. Used 2,666 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isUsedAs
    affects:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Affects'. X <affects> Y. Action of agent X changes the state or location of Y. E.g. water depletion <affects> groundwater table, mechanical damage <affects> “transporting quality”. Do not use for diseases or disorders; for those, use <afflicts/is afflicted by>. Used 2,506 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#affects
    isAffectedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is affected by'. Y <is affected by> X. An object Y changes state or location because of an action of an agent X. E.g. trees <is affected by> arboricides, transporting quality <is affected by> mechanical damage. Do not use for diseases or disorders; for those, use <afflicts/is afflicted by>. Used 2,506 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isAffectedBy
    isPartOfSubvocabulary:
      type: array
      items:
        type: string
      description: Agrontology 'Is part of subvocabulary'. Used 1,967 times on 42,100 AGROVOC concepts (release 2026-11-05).
      x-ngsi:
        type: Property
        model: http://aims.fao.org/aos/agrontology#isPartOfSubvocabulary
    hasPathogen:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has pathogen'. X <has pathogen> Y. Organism X has pathogen Y. Pathogens are pathogenic microorganism such as viruses, bacteria and fungi. E.g. Olea europaea <has pathogen> Xylella fastidiosa. Used 1,397 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasPathogen
    isPathogenOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is pathogen of'. Y <is pathogen of> X . Y is pathogen of organism X. E.g. Xylella fastidiosa <is pathogen of> Olea europaea. Used 1,397 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isPathogenOf
    isUsedIn:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is used in'. X <is used in> Y. X is habitually used in Y, it is normal to use X in the practice of Y. E.g. “pheromones” <is used in> “pheromone traps”, “trains” <is used in> “rail transport”. Used 1,384 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isUsedIn
    makeUseOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Make use of'. Y <make use of> X. Activity Y makes use of process or input X. E.g. “navigation” <make use of> ”navigational aids”, “precision agriculture” <make use of> ”geographical information systems”, “rail transport” <make use of> “trains”. Used 1,384 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#makeUseOf
    hasComponent:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has component'. Y <has component> X. An object X that is a part of a whole Y and also has an existence independently from Y. E.g. trees <has component> leaves, vehicle systems <has component> engines. Used 781 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasComponent
    isComponentOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is component of'. X <is component of> Y. An object X that is a part of a whole Y, also has an existence independently from Y. E.g. leaves <is component of> trees, engines <is component of> vehicle systems. Used 781 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isComponentOf
    hasObjectOfActivity:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has object of activity'. X <has object of activity> Y. Activity X focuses on Y. E.g. “shearing” <has object of activity> “wool”, “ratification” <has object of activity> “treaties”. Used 760 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasObjectOfActivity
    isObjectOfActivity:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is object of activity'. Y <is object of activity> X. Y is the focus of activity X. E.g. “wool” <is object of activity> shearing”, “treaties <is object of activity> “ratification”. Used 760 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isObjectOfActivity
    causes:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Causes'. X <causes> Y. Agent X (animate or inanimate) brings about a result Y. E.g. prions <causes> spongiform encephalopathy, soil moisture deficit <causes> wilting. Used 757 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#causes
    isCausedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is caused by'. Y <is caused by> X. A result Y occurred because of an agent X (animate or inanimate). E.g. spongiform encephalopathy <is caused by> “prions”, soil moisture deficit” <is caused by> wilting. Used 757 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isCausedBy
    isProducedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is produced by'. X <is produced by> Y. Restrict use to natural processes (such as fruits growing on plants, eggs, milk) - but also chemical processes. E.g. “honey” <is produced by> “honey bees”, “potatoes” <is produced by> “Solanum tuberosum. However, “cheese-making” <has product>” cheese”. Used 674 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isProducedBy
    produces:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Produces'. Y <produces> X. E.g. “honey bees” <produces>“honey”, “Solanum tuberosum” <produces> potatoes. However, “cheese-making” <has product>”cheese”. Used 674 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#produces
    historyNote:
      type: object
      propertyNames:
        pattern: ^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$
      additionalProperties:
        type: array
        items:
          type: string
      description: 'A note about the past state/use/meaning of a concept. Used 532 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag.'
      x-ngsi:
        type: Property
        model: http://www.w3.org/2004/02/skos/core#historyNote
    isSpatiallyIncludedIn:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is spatially included in'. Y <is spatially included in> X. Spatial region Y is an inalienable spatial part of spatial region X. E.g. African inland waters <is spatially included in> Africa, Peru <is spatially included in> Andean region. Used 529 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isSpatiallyIncludedIn
    spatiallyIncludes:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Spatially includes'. X <spatially includes> Y. Region X spatially includes as inalienable part the spatial region Y. E.g. Africa <spatially includes> African inland waters, Andean region <spatially includes> Peru. Used 529 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#spatiallyIncludes
    hasMember:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has member'. Y <has member> X. A social or political group Y consists of one or more subsidiary social or political units (group or individual) X. E.g. Francophone Africa <has member> Benin, bee colonies <has member> worker bees. Limit use to geographical or socio-political units. Do not use for grouping organisms by use, climate, or taxonomic rank. Use <includes> / <included in> if describing spatial or temporal relation, if more loose than <has part/is part of>. Used 509 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasMember
    isMemberOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is member of'. X <isMemberOf> Y. A social or political unit (group or individual) X belongs to a social or political group Y. E.g. cow <isMemberOf> herd; Algeria, Benin, Burkina Faso, etc. <isMemberOf> Francophone Africa. Used 509 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isMemberOf
    isProcessFor:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is process for'. Y <is process for> X. One or more actions, activities, methods Y that produce a change or development for X. E.g. ”sterilization” <is process for> “sterile insect release”, “alcoholic fermentation” <is process for> “winemaking”. Used 500 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isProcessFor
    usesProcess:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Uses process'. X <uses process> Y. X uses one or more actions, activities, methods Y as a process. E.g. “winter crops” <uses process> “vernalization”, “canning” <uses process> “sterilizing”. Used 500 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#usesProcess
    hasProperty:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has property'. X <has property> Y. A property might be a quality or trait. E.g. “seed” <has property> “seed size, “medicinal plants” <has property> “medicinal properties”. Used 335 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasProperty
    isPropertyOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is property of'. Y <is property of> X. A property might be a quality or trait. E.g. “seed viability” <is property of> “seed”, “medicinal properties” <is property of> “medicinal plants”. Used 335 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isPropertyOf
    isDerivedFrom:
      type: array
      items:
        type: string
        format: uri
      description: 'Agrontology ''Is derived from''. X <is derived from> Y. A substance or product X obtained exclusively from source Y without any additional substance or product. E.g. “almond oil” <is derived from> “almonds”, “orange juice” <is derived from> “sweet oranges”. Use to relate an organism with a derived product: “mutton” <is derived from> “sheep”. Used 285 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).'
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isDerivedFrom
    isSourceOf:
      type: array
      items:
        type: string
        format: uri
      description: 'Agrontology ''Is source of''. Y <is source of> X. E.g. “almonds <is source of> “almond oil”, “sweet oranges”<is source of> “orange juice. Use to relate an organism with a derived product: “sheep” <is source of> “mutton”. Used 285 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).'
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isSourceOf
    m49Code:
      type: string
      description: Agrontology 'M49 code'. UN M49 or the Standard Country or Area Codes for Statistical Use (Series M, No. 49) is a standard for area codes used by the United Nations for statistical purposes, developed and maintained by the United Nations Statistics Division. Used 283 times on 42,100 AGROVOC concepts (release 2026-11-05).
      x-ngsi:
        type: Property
        model: http://aims.fao.org/aos/agrontology#m49Code
    isStudiedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is studied by'. X <is studied by> Y. Concept X is studied by field, science or group Y. E.g. “palaeontology”<is studied by> palaeontologists”, “working conditions” <is studied by> “ergonomics”. Used 270 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isStudiedBy
    study:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Study'. Y <study> X. Field, science or group Y studies concept X. E.g. “sedimentology” <study> “sediment”, “wood anatomy” <study> “heartwood”. Used 270 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#study
    broadMatch:
      type: array
      items:
        type: string
        format: uri
      description: States a hierarchical mapping link to a more general concept in another scheme. Used 261 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are IRIs outside AGROVOC (other thesauri, images), kept as published.
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2004/02/skos/core#broadMatch
    hasCodeISO3Country:
      type: string
      description: Agrontology 'Has ISO 3 country code'. The International Standard for country codes and codes for their subdivisions. Alpha-3 code – a three-letter code that represents a country name, which is usually more closely related to the country name Used 220 times on 42,100 AGROVOC concepts (release 2026-11-05).
      x-ngsi:
        type: Property
        model: http://aims.fao.org/aos/agrontology#hasCodeISO3Country
    compose:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Compose'. Y <compose> X. Y is the material or substance of which X is composed. E.g. “microbial flora” <compose> soil flora, “volcanic materials” <compose> tuff. Used 207 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#compose
    isComposedOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is composed of'. X <is composed of> Y. X is composed of material or substance Y . E.g. “soil flora” <is composed of> “microbial flora”, “tuff”<is composed of> “volcanic materials”. Used 207 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isComposedOf
    hasDisease:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has disease'. X <has disease> Y. Organism X can have disease Y. E.g. “Sorghum” <has disease> “loose smut of sorghum”, honey bees <has disease> varroosis. Organism to disease relationship. Used 178 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasDisease
    isDiseaseFor:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is disease for'. Y <is disease for> X. Disease Y is disease of organism X. E.g. “loose smut of sorghum”<is disease for> “Sorghum, varroosis <is disease for> honey bees. Disease to organism relationship. Used 178 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isDiseaseFor
    hasCommonNameConcept:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has common name concept'. Y <has common name concept> X. Y is a scientifically defined concept for an organism or a group of organisms with scientific name as labels, having a specific taxonomic rank. Apis mellifera” <has common name concept> “honey bees”. Use at concept level when common name and scientific name are separate concepts. For label-to-label relationship for use within a concept, use <has scientific name / scientific name of>. Used 175 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasCommonNameConcept
    hasTaxonomicConcept:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has taxonomic concept'. X <has taxonomic concept> Y. X is a common name concept for an organism or organism group. Y is the scientifically defined concept name for the same organism or a group of organisms, having a specific taxonomic rank. E.g. “honey bees” <has taxonomic concept> ”Apis mellifera”. Use at concept level when common name and scientific name are separate concepts. For label-to-label relationship for use within a concept, use <has scientific name / scientific name of>. Used 175 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasTaxonomicConcept
    hasGoalOrProcess:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has goal or process'. X <has goal or process> Y. X has intended goal or process Y. E.g. “veterinary services” <has goal or process> “animal health”, “coppicing” <has goal or process> “natural regeneration”. Used 145 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasGoalOrProcess
    isAchievedByMeansOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is achieved by means of'. Y <is achieved by means of> X. Y is an objective or process used by X, without Y necessarily being part of X. E.g. “mating disruption” <is achieved by means of> “pheromone analogues”, “decision making” <is achieved by means of> “decision support systems”. Used 145 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isAchievedByMeansOf
    isMadeFrom:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is made from'. X <is made from> Y. Product X is mainly made from substance or a product Y. E.g. sheep cheese <is made from> ewe milk, concrete <is made from> cement, bacon <is made from> pork. Stronger processing element than <is source of>. Used 131 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isMadeFrom
    isUsedToMake:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is used to make'. Y <is used to make> X. A substance or a product Y is used to make product X. E.g. ewe milk <is used to make> sheep cheese, cement <is used to make> concrete, pork <is used to make> bacon. Stronger processing element than <is source of>. Used 131 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isUsedToMake
    hasProduct:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has product'. X <has product> Y. X is the source of product Y, with a processing element. E.g. “logging”<has product> “logging wastes”, “Spain” <has product> “sherry”. Used 102 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasProduct
    productOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Product of'. Y <product of> X, with a processing element. Y is produced or manufactured as a result or consequence of X. E.g. “logging wastes” <product of> “logging”. However, “honey” <is produced by> “honey bees”. Used 102 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#productOf
    afflicts:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Afflicts'. X <afflicts> Y. The disease or disorder X could have negative effects in Y, such as adversely affect the health of an organism or body part Y. E.g. endocrine diseases <afflicts> endocrine glands, “glossitis” <afflicts> “tongue”. Used 97 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#afflicts
    isAfflictedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is afflicted by'. Y <is Afflicted By> X. The health or wellbeing of an organism part Y could adversely be affected by the disease X. E.g. endocrine glands <is Afflicted By> endocrine diseases, “tongue” <is Afflicted By> “glossitis”. Used 97 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isAfflictedBy
    narrowMatch:
      type: array
      items:
        type: string
        format: uri
      description: States a hierarchical mapping link to a more specific concept in another scheme. Used 72 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are IRIs outside AGROVOC (other thesauri, images), kept as published.
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2004/02/skos/core#narrowMatch
    isMeasuredBy:
      type: array
      items:
        type: string
        format: uri
      description: 'Agrontology ''Is measured by''. X <is measured by> Y. A quantitative property of X is measured by Y. For example: “temperature” <is measured by> “thermometers”, “social change” <is measured by> “social indicators. Used 67 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).'
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isMeasuredBy
    measures:
      type: array
      items:
        type: string
        format: uri
      description: 'Agrontology ''Measures''. Y <measures> X. Y is used to measure a quantitative property of X. For example: “thermometers” <measures> “temperature”, “social indicators” <measures> ”social change”. Used 67 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).'
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#measures
    depiction:
      type: array
      items:
        type: string
        format: uri
      description: An image that depicts the concept. Used 59 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are IRIs outside AGROVOC (other thesauri, images), kept as published.
      x-ngsi:
        type: Relationship
        model: http://xmlns.com/foaf/0.1/depiction
    hasPest:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has pest'. Y <has pest> X. An organism Y in which the pest X causes harm. Pests are insects, nematodes and rodents that cause damage. E.g. Apis mellifera <has pest> Varroa destructor, Olea europaea <has pest> Bactrocera oleae. Used 57 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasPest
    pestOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is a pest of'. X <pest of> Y. Pest X causes harm to organism Y. E.g. Varroa destructor <pest of> Apis mellifera. Used 57 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#pestOf
    hasType:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has type'. X <has type> Y. Concept X has types Y. <type of> is broader and quite similar to <skos:broader>, but it is not exclusive. E.g. “horse gaits” <has type> “gallop”, but also elephants and camels can gallop. Used 38 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasType
    typeOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Type of'. Y <type of> X. Concept Y is a type of X. <type of> is broader and quite similar to <skos:broader>, but it is not exclusive. E.g. “gallop” <type of> “horse gaits”, but also elephants and camels can gallop. Used 38 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#typeOf
    hasPart:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has part'. X <has part> Y. A composite entity X that can be identified as being composed of one or more parts, between which Y. E.g. “stems” <has part> “cortex”, “roots” <has part>“root nodules”. Use this relationship when none of the other lower partitive relations (<has component>, <is composed of>, <member>) apply. Used 37 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasPart
    isPartOf:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is part of'. Y <is part of> X. X is composed of one or more parts, where Y is one part. E.g. “cortex” <is part of> “stems”, “root nodules” <is part of> “roots. Use this relationship when none of the other lower partitive relations (<is composed of>, <has member>) apply. Used 37 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isPartOf
    note:
      type: object
      propertyNames:
        pattern: ^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$
      additionalProperties:
        type: array
        items:
          type: string
      description: 'A general note, for any purpose. Used 30 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag.'
      x-ngsi:
        type: Property
        model: http://www.w3.org/2004/02/skos/core#note
    hasSymptom:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has symptom'. X <has symptom> Y. A disease or disorder X presents disease characteristic Y in an organism. E.g. malnutrition <has symptom> thinness, septicaemia <has symptom> septic shock. Used 29 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasSymptom
    indicates:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Indicates'. Y <indicates> X. A disease or disorder characteristic Y in an organism indicates disease X. E.g. septic shock <indicates> septicaemia. Use only for symptoms of diseases and disorders, not for measurements. Used 29 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#indicates
    isPreventedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is prevented by'. X <is prevented by> Y. X can be reduced, interrupted or prevented by Y. E.g. disease transmission <is prevented by> hand hygiene, occupational hazards <is prevented by> safety at work. Used 28 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isPreventedBy
    prevents:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Prevents'. Y <prevents> X. Y is an element which prevents, interrupts or reduces harm or damage X. E.g. “hand hygiene” <prevents> “disease transmission”, “safety at work”<prevents> “occupational hazards”. Used 28 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#prevents
    topConceptOf:
      type: array
      items:
        type: string
        format: uri
      description: Relates a concept to the concept scheme that it is a top level concept of. Used 25 times on 42,100 AGROVOC concepts (release 2026-11-05). Target is the AGROVOC ConceptScheme entity (urn:ngsi-ld:ConceptScheme:agrovoc).
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2004/02/skos/core#topConceptOf
    surroundedBy:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Surrounded by'. X <surrounded by> Y. The object X is physically surrounded by object Y. E.g. “pupae” <surrounded by> “cocoons“, endosperm” <surrounded by> “aleurone cells. Use only for the terms that are physically immediately adjacent to each other. For geography use <is spatially included in>. Used 20 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#surroundedBy
    surrounds:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Surrounds'. Y <surrounds> X. The object Y is physically surrounding object X. E.g. “cocoons” <surrounds> “pupae“, aleurone cells” <surrounds> “endosperm. Use only for the terms that are physically immediately adjacent to each other. For geography use <spatially Includes>. Used 20 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#surrounds
    relatedMatch:
      type: array
      items:
        type: string
        format: uri
      description: States an associative mapping link to a concept in another scheme. Used 13 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are IRIs outside AGROVOC (other thesauri, images), kept as published.
      x-ngsi:
        type: Relationship
        model: http://www.w3.org/2004/02/skos/core#relatedMatch
    hasHost:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Has vector or host'. X <has vector or host> Y. X has organism host or vector Y. E.g. “Plasmodium” <has host> ”Anopheles”. Used 9 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#hasHost
    isHostFor:
      type: array
      items:
        type: string
        format: uri
      description: Agrontology 'Is vector or host for'. Y <Is vector or host for> X. Organism Y is host or vector for X. E.g. “Anopheles” <is vector or host for> ”Plasmodium”. Used 9 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://aims.fao.org/aos/agrontology#isHostFor
    isReplacedBy:
      type: array
      items:
        type: string
        format: uri
      description: A related resource that supplants, displaces or supersedes the described resource. Used 3 times on 42,100 AGROVOC concepts (release 2026-11-05). Targets are AGROVOC Concept entities (urn:ngsi-ld:Concept:c_<code>).
      x-ngsi:
        type: Relationship
        model: http://purl.org/dc/terms/isReplacedBy
    example:
      type: object
      propertyNames:
        pattern: ^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$
      additionalProperties:
        type: array
        items:
          type: string
      description: 'An example of the use of a concept. Used 3 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag.'
      x-ngsi:
        type: Property
        model: http://www.w3.org/2004/02/skos/core#example
    deprecated:
      type: boolean
      description: True if the resource is deprecated. Used 1 times on 42,100 AGROVOC concepts (release 2026-11-05).
      x-ngsi:
        type: Property
        model: http://www.w3.org/2002/07/owl#deprecated
    changeNote:
      type: object
      propertyNames:
        pattern: ^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$
      additionalProperties:
        type: array
        items:
          type: string
      description: 'A note about a modification to a concept or label. Used 1 times on 42,100 AGROVOC concepts (release 2026-11-05). Language map: a list of strings per BCP 47 language tag.'
      x-ngsi:
        type: Property
        model: http://www.w3.org/2004/02/skos/core#changeNote
  type: object
  description: An idea or notion; a unit of thought (skos:Concept). In AGROVOC, one of about 42,100 concepts covering agriculture, food, nutrition, fisheries, forestry, environment and related domains, labelled in up to 42 languages and linked by SKOS hierarchical/associative relations, mappings to other vocabularies, and the Agrontology's specific relations (e.g. hasPest, isProducedBy, hasTaxonomicRank). Attributes are the properties actually used on AGROVOC concepts in release 2026-11-05 (counted on the AGROVOC SPARQL endpoint), named exactly as in SKOS, SKOS-XL, DCMI and the Agrontology.
  required:
  - id
  - type
  - prefLabel
  - skosxl:prefLabel
  - inScheme
  x-version: 0.0.1
  x-model-tags: AGROVOC,FAO,SKOS,SKOS-XL,Agrontology,Thesaurus,Agrifood
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/agrovoc/models/Concept/schema.json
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

#### Concept NGSI-v2 key-values Example

Here is an example of a Concept in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Concept:c_8373",
  "type": "Concept",
  "prefLabel": {
    "ar": "حنطة",
    "be": "пшаніца (зерне)",
    "cs": "pšenice",
    "da": "hvede",
    "de": "Weizen",
    "en": "wheat",
    "es": "Trigo",
    "fa": "گندم‌ها",
    "fr": "blé",
    "hi": "गेहूँ",
    "hu": "búza",
    "it": "Grani (cereali)",
    "ja": "コムギ",
    "ka": "ხორბალი (მარცვალი)",
    "ko": "밀",
    "lo": "ເຂົ້າສາລີ",
    "ms": "Gandum",
    "nb": "hvete",
    "pl": "Pszenica (ziarno)",
    "pt": "trigo",
    "pt-BR": "trigo",
    "ro": "grâu",
    "ru": "пшеница (зерно)",
    "sk": "pšenice",
    "sv": "vete",
    "sw": "ngano",
    "th": "ข้าวสาลี",
    "tr": "buğday",
    "zh": "小麦"
  },
  "skosxl:prefLabel": [
    "urn:ngsi-ld:Label:xl_ar_1299486836289",
    "urn:ngsi-ld:Label:xl_be_2fb76050",
    "urn:ngsi-ld:Label:xl_cs_1299486836304",
    "urn:ngsi-ld:Label:xl_da_2609de05",
    "urn:ngsi-ld:Label:xl_de_1299486836321",
    "urn:ngsi-ld:Label:xl_en_f5003f79",
    "urn:ngsi-ld:Label:xl_es_1299486836565",
    "urn:ngsi-ld:Label:xl_fa_1299486836584",
    "urn:ngsi-ld:Label:xl_fr_1299486836605",
    "urn:ngsi-ld:Label:xl_hi_1299486836627",
    "urn:ngsi-ld:Label:xl_hu_1299486836652",
    "urn:ngsi-ld:Label:xl_it_1299486836677",
    "urn:ngsi-ld:Label:xl_ja_1299486836705",
    "urn:ngsi-ld:Label:xl_ka_dcd56529",
    "urn:ngsi-ld:Label:xl_ko_1299486836735",
    "urn:ngsi-ld:Label:xl_lo_1299486836767",
    "urn:ngsi-ld:Label:xl_ms_1310523931040",
    "urn:ngsi-ld:Label:xl_nb_129df745",
    "urn:ngsi-ld:Label:xl_pl_1299486836799",
    "urn:ngsi-ld:Label:xl_pt-BR_d498aae2",
    "urn:ngsi-ld:Label:xl_pt_1299486836834",
    "urn:ngsi-ld:Label:xl_ro_6078e386",
    "urn:ngsi-ld:Label:xl_ru_1299486836870",
    "urn:ngsi-ld:Label:xl_sk_1299486836907",
    "urn:ngsi-ld:Label:xl_sv_47637fc0",
    "urn:ngsi-ld:Label:xl_sw_a74cc04d",
    "urn:ngsi-ld:Label:xl_th_1299486836945",
    "urn:ngsi-ld:Label:xl_tr_8373_1321792061025",
    "urn:ngsi-ld:Label:xl_zh_1299486836985"
  ],
  "altLabel": {
    "en": [
      "wheats"
    ],
    "fr": [
      "froment"
    ],
    "tr": [
      "ekin"
    ]
  },
  "skosxl:altLabel": [
    "urn:ngsi-ld:Label:xl-466c1dc2-474c-4abe-bc33-0ff3ed03bded",
    "urn:ngsi-ld:Label:xl_en_1299486836341",
    "urn:ngsi-ld:Label:xl_fr_1299486837083"
  ],
  "broader": [
    "urn:ngsi-ld:Concept:c_1474"
  ],
  "narrower": [
    "urn:ngsi-ld:Concept:c_11456",
    "urn:ngsi-ld:Concept:c_14386"
  ],
  "modified": "2025-12-19T10:28:04",
  "inScheme": [
    "urn:ngsi-ld:ConceptScheme:agrovoc"
  ],
  "created": "2011-11-20T20:27:41Z",
  "exactMatch": [
    "http://metadata.un.org/thesaurus/1007002",
    "http://opendata.inrae.fr/thesaurusINRAE/c_3059",
    "http://zbw.eu/stw/descriptor/14098-1",
    "https://d-nb.info/gnd/4065287-7"
  ],
  "definition": [
    {
      "value": "القمح المشاع والقاسي هما النوعان الرئيسيان. الأصناف الرئيسية للقمح المشاع هي الربيعي والشتوي، الصلب والطري، الأحمر والأبيض. يستعمل القمح أساسا لتغذية الإنسان، خاصة على شكل خبز ومَعكَرونة وبيتزا. يُستعمل في البلدان المتطورة 35 %تقريبا من مجموع الإمدادات لغرض تغذية الحيوان. من ناحية أخرى، وعلى الصعيد العالمي، تمثل السعرات الحرارية من القمح 18 %تقريبا من مجموع السعرات الحرارية المتوفرة لاستهلاك الإنسان.",
      "language": "ar",
      "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
      "created": "2025-12-19T10:28:04"
    },
    {
      "value": "It is the grains obtained from varieties of the species Triticum aestivum L. Common and durum wheat are the main types. The main varieties of common wheat are spring and winter, hard and soft, and red and white. Wheat is used mainly for human food, particularly in the form of bread, macaroni and pizza. In developed countries about 35% of total supply is used for feed. At world level, however, calories from wheat account for about 19% of total calories available for human consumption.",
      "language": "en",
      "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
      "created": "2025-12-19T10:26:33"
    },
    {
      "value": "Es el grano obtenido de las variedades de la especie Triticum aestivum L. Los principales tipos son el trigo común y el trigo duro. Las principales variedades del primer tipo son el trigo de primavera y el de invierno, el duro y el blando, el rojo y el blanco. El trigo se utiliza sobre todo como alimento humano, particularmente en forma de pan, pasta alimenticia y pizza. En países desarrollados, alrededor del 35 por ciento de la producción se utiliza como alimento para animales. Sin embargo, a nivel mundial las calorías procedentes del trigo constituyen alrededor del 19 por ciento del total de las calorías disponibles para consumo humano.",
      "language": "es",
      "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
      "created": "2025-12-19T10:27:01"
    },
    {
      "value": "C'est constitué de grains provenant des variétés de l’espèce Triticum aestivum L. Les principaux types sont le blé tendre et le blé dur. Les principales variétés sont les variétés de printemps et d’hiver, les blés de force et ceux ayant une moindre force boulangère et les blés rouge et blanc. Le blé est essentiellement utilisé en alimentation humaine, notamment sous la forme de pain, de macaroni et de pizza. Dans les pays développés, près de 35 % de la production mondiale est utilisée pour l’alimentation animale. Au niveau mondial, cependant, les calories fournies par le blé représentent près de 19 % du nombre total de calories disponibles pour la consommation humaine.",
      "language": "fr",
      "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
      "created": "2025-12-19T10:27:23"
    },
    {
      "value": "Buğdaygiller familyasından, %13 protein içeriği ile insan beslenmesinde en önemli bitkisel protein kaynağını oluşturan, tek yıllık otsu bitki cinsi.",
      "language": "tr",
      "source": "http://terim.tuba.gov.tr/",
      "created": "2024-03-25T13:32:12"
    },
    {
      "value": "小麦属有多个种,分别为普通小麦(T. aestivum),硬粒小麦(T. durum)和斯佩耳特小麦(T. spelta)。 普通小麦和硬粒小麦为小麦的两种主要类型。普通小麦的主要品种包括冬春小麦，软质和硬质小麦，以及红色和白色小麦。小麦主要用人类食物，尤其以面包、通心面和比萨饼的形式食用。在发达国家，大约小麦总产量的35%都用作饲料。然而，世界上小麦所提供的热量大约占人类所消耗总热量的19%。",
      "language": "zh",
      "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
      "created": "2025-12-19T10:27:50"
    }
  ],
  "isIncludedIn": [
    "urn:ngsi-ld:Concept:c_30cb8ca3"
  ],
  "isProducedBy": [
    "urn:ngsi-ld:Concept:c_7337",
    "urn:ngsi-ld:Concept:c_7950",
    "urn:ngsi-ld:Concept:c_8412",
    "urn:ngsi-ld:Concept:c_acb41f25",
    "urn:ngsi-ld:Concept:c_e87805fe"
  ],
  "isSourceOf": [
    "urn:ngsi-ld:Concept:c_019ee1cc",
    "urn:ngsi-ld:Concept:c_25511"
  ],
  "sameAs": "http://aims.fao.org/aos/agrovoc/c_8373",
  "source": "AGROVOC release 2026-11-05, record http://aims.fao.org/aos/agrovoc/c_8373 retrieved from the AGROVOC SPARQL endpoint https://agrovoc.fao.org/sparql (FAO, CC-BY-4.0)",
  "dataProvider": "FAO AGROVOC"
}
```

</details>

#### Concept NGSI-v2 normalized Example

Here is an example of a Concept in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Concept:c_8373",
  "type": "Concept",
  "prefLabel": {
    "type": "StructuredValue",
    "value": {
      "ar": "حنطة",
      "be": "пшаніца (зерне)",
      "cs": "pšenice",
      "da": "hvede",
      "de": "Weizen",
      "en": "wheat",
      "es": "Trigo",
      "fa": "گندم‌ها",
      "fr": "blé",
      "hi": "गेहूँ",
      "hu": "búza",
      "it": "Grani (cereali)",
      "ja": "コムギ",
      "ka": "ხორბალი (მარცვალი)",
      "ko": "밀",
      "lo": "ເຂົ້າສາລີ",
      "ms": "Gandum",
      "nb": "hvete",
      "pl": "Pszenica (ziarno)",
      "pt": "trigo",
      "pt-BR": "trigo",
      "ro": "grâu",
      "ru": "пшеница (зерно)",
      "sk": "pšenice",
      "sv": "vete",
      "sw": "ngano",
      "th": "ข้าวสาลี",
      "tr": "buğday",
      "zh": "小麦"
    }
  },
  "skosxl:prefLabel": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Label:xl_ar_1299486836289",
      "urn:ngsi-ld:Label:xl_be_2fb76050",
      "urn:ngsi-ld:Label:xl_cs_1299486836304",
      "urn:ngsi-ld:Label:xl_da_2609de05",
      "urn:ngsi-ld:Label:xl_de_1299486836321",
      "urn:ngsi-ld:Label:xl_en_f5003f79",
      "urn:ngsi-ld:Label:xl_es_1299486836565",
      "urn:ngsi-ld:Label:xl_fa_1299486836584",
      "urn:ngsi-ld:Label:xl_fr_1299486836605",
      "urn:ngsi-ld:Label:xl_hi_1299486836627",
      "urn:ngsi-ld:Label:xl_hu_1299486836652",
      "urn:ngsi-ld:Label:xl_it_1299486836677",
      "urn:ngsi-ld:Label:xl_ja_1299486836705",
      "urn:ngsi-ld:Label:xl_ka_dcd56529",
      "urn:ngsi-ld:Label:xl_ko_1299486836735",
      "urn:ngsi-ld:Label:xl_lo_1299486836767",
      "urn:ngsi-ld:Label:xl_ms_1310523931040",
      "urn:ngsi-ld:Label:xl_nb_129df745",
      "urn:ngsi-ld:Label:xl_pl_1299486836799",
      "urn:ngsi-ld:Label:xl_pt-BR_d498aae2",
      "urn:ngsi-ld:Label:xl_pt_1299486836834",
      "urn:ngsi-ld:Label:xl_ro_6078e386",
      "urn:ngsi-ld:Label:xl_ru_1299486836870",
      "urn:ngsi-ld:Label:xl_sk_1299486836907",
      "urn:ngsi-ld:Label:xl_sv_47637fc0",
      "urn:ngsi-ld:Label:xl_sw_a74cc04d",
      "urn:ngsi-ld:Label:xl_th_1299486836945",
      "urn:ngsi-ld:Label:xl_tr_8373_1321792061025",
      "urn:ngsi-ld:Label:xl_zh_1299486836985"
    ]
  },
  "altLabel": {
    "type": "StructuredValue",
    "value": {
      "en": [
        "wheats"
      ],
      "fr": [
        "froment"
      ],
      "tr": [
        "ekin"
      ]
    }
  },
  "skosxl:altLabel": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Label:xl-466c1dc2-474c-4abe-bc33-0ff3ed03bded",
      "urn:ngsi-ld:Label:xl_en_1299486836341",
      "urn:ngsi-ld:Label:xl_fr_1299486837083"
    ]
  },
  "broader": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Concept:c_1474"
    ]
  },
  "narrower": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Concept:c_11456",
      "urn:ngsi-ld:Concept:c_14386"
    ]
  },
  "modified": {
    "type": "Text",
    "value": "2025-12-19T10:28:04"
  },
  "inScheme": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:ConceptScheme:agrovoc"
    ]
  },
  "created": {
    "type": "Text",
    "value": "2011-11-20T20:27:41Z"
  },
  "exactMatch": {
    "type": "URL",
    "value": [
      "http://metadata.un.org/thesaurus/1007002",
      "http://opendata.inrae.fr/thesaurusINRAE/c_3059",
      "http://zbw.eu/stw/descriptor/14098-1",
      "https://d-nb.info/gnd/4065287-7"
    ]
  },
  "definition": {
    "type": "StructuredValue",
    "value": [
      {
        "value": "القمح المشاع والقاسي هما النوعان الرئيسيان. الأصناف الرئيسية للقمح المشاع هي الربيعي والشتوي، الصلب والطري، الأحمر والأبيض. يستعمل القمح أساسا لتغذية الإنسان، خاصة على شكل خبز ومَعكَرونة وبيتزا. يُستعمل في البلدان المتطورة 35 %تقريبا من مجموع الإمدادات لغرض تغذية الحيوان. من ناحية أخرى، وعلى الصعيد العالمي، تمثل السعرات الحرارية من القمح 18 %تقريبا من مجموع السعرات الحرارية المتوفرة لاستهلاك الإنسان.",
        "language": "ar",
        "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
        "created": "2025-12-19T10:28:04"
      },
      {
        "value": "It is the grains obtained from varieties of the species Triticum aestivum L. Common and durum wheat are the main types. The main varieties of common wheat are spring and winter, hard and soft, and red and white. Wheat is used mainly for human food, particularly in the form of bread, macaroni and pizza. In developed countries about 35% of total supply is used for feed. At world level, however, calories from wheat account for about 19% of total calories available for human consumption.",
        "language": "en",
        "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
        "created": "2025-12-19T10:26:33"
      },
      {
        "value": "Es el grano obtenido de las variedades de la especie Triticum aestivum L. Los principales tipos son el trigo común y el trigo duro. Las principales variedades del primer tipo son el trigo de primavera y el de invierno, el duro y el blando, el rojo y el blanco. El trigo se utiliza sobre todo como alimento humano, particularmente en forma de pan, pasta alimenticia y pizza. En países desarrollados, alrededor del 35 por ciento de la producción se utiliza como alimento para animales. Sin embargo, a nivel mundial las calorías procedentes del trigo constituyen alrededor del 19 por ciento del total de las calorías disponibles para consumo humano.",
        "language": "es",
        "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
        "created": "2025-12-19T10:27:01"
      },
      {
        "value": "C'est constitué de grains provenant des variétés de l’espèce Triticum aestivum L. Les principaux types sont le blé tendre et le blé dur. Les principales variétés sont les variétés de printemps et d’hiver, les blés de force et ceux ayant une moindre force boulangère et les blés rouge et blanc. Le blé est essentiellement utilisé en alimentation humaine, notamment sous la forme de pain, de macaroni et de pizza. Dans les pays développés, près de 35 % de la production mondiale est utilisée pour l’alimentation animale. Au niveau mondial, cependant, les calories fournies par le blé représentent près de 19 % du nombre total de calories disponibles pour la consommation humaine.",
        "language": "fr",
        "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
        "created": "2025-12-19T10:27:23"
      },
      {
        "value": "Buğdaygiller familyasından, %13 protein içeriği ile insan beslenmesinde en önemli bitkisel protein kaynağını oluşturan, tek yıllık otsu bitki cinsi.",
        "language": "tr",
        "source": "http://terim.tuba.gov.tr/",
        "created": "2024-03-25T13:32:12"
      },
      {
        "value": "小麦属有多个种,分别为普通小麦(T. aestivum),硬粒小麦(T. durum)和斯佩耳特小麦(T. spelta)。 普通小麦和硬粒小麦为小麦的两种主要类型。普通小麦的主要品种包括冬春小麦，软质和硬质小麦，以及红色和白色小麦。小麦主要用人类食物，尤其以面包、通心面和比萨饼的形式食用。在发达国家，大约小麦总产量的35%都用作饲料。然而，世界上小麦所提供的热量大约占人类所消耗总热量的19%。",
        "language": "zh",
        "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
        "created": "2025-12-19T10:27:50"
      }
    ]
  },
  "isIncludedIn": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Concept:c_30cb8ca3"
    ]
  },
  "isProducedBy": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Concept:c_7337",
      "urn:ngsi-ld:Concept:c_7950",
      "urn:ngsi-ld:Concept:c_8412",
      "urn:ngsi-ld:Concept:c_acb41f25",
      "urn:ngsi-ld:Concept:c_e87805fe"
    ]
  },
  "isSourceOf": {
    "type": "URL",
    "value": [
      "urn:ngsi-ld:Concept:c_019ee1cc",
      "urn:ngsi-ld:Concept:c_25511"
    ]
  },
  "sameAs": {
    "type": "URL",
    "value": "http://aims.fao.org/aos/agrovoc/c_8373"
  },
  "source": {
    "type": "Text",
    "value": "AGROVOC release 2026-11-05, record http://aims.fao.org/aos/agrovoc/c_8373 retrieved from the AGROVOC SPARQL endpoint https://agrovoc.fao.org/sparql (FAO, CC-BY-4.0)"
  },
  "dataProvider": {
    "type": "Text",
    "value": "FAO AGROVOC"
  }
}
```

</details>

#### Concept NGSI-LD key-values Example

Here is an example of a Concept in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Concept:c_8373",
  "type": "Concept",
  "prefLabel": {
    "ar": "حنطة",
    "be": "пшаніца (зерне)",
    "cs": "pšenice",
    "da": "hvede",
    "de": "Weizen",
    "en": "wheat",
    "es": "Trigo",
    "fa": "گندم‌ها",
    "fr": "blé",
    "hi": "गेहूँ",
    "hu": "búza",
    "it": "Grani (cereali)",
    "ja": "コムギ",
    "ka": "ხორბალი (მარცვალი)",
    "ko": "밀",
    "lo": "ເຂົ້າສາລີ",
    "ms": "Gandum",
    "nb": "hvete",
    "pl": "Pszenica (ziarno)",
    "pt": "trigo",
    "pt-BR": "trigo",
    "ro": "grâu",
    "ru": "пшеница (зерно)",
    "sk": "pšenice",
    "sv": "vete",
    "sw": "ngano",
    "th": "ข้าวสาลี",
    "tr": "buğday",
    "zh": "小麦"
  },
  "skosxl:prefLabel": [
    "urn:ngsi-ld:Label:xl_ar_1299486836289",
    "urn:ngsi-ld:Label:xl_be_2fb76050",
    "urn:ngsi-ld:Label:xl_cs_1299486836304",
    "urn:ngsi-ld:Label:xl_da_2609de05",
    "urn:ngsi-ld:Label:xl_de_1299486836321",
    "urn:ngsi-ld:Label:xl_en_f5003f79",
    "urn:ngsi-ld:Label:xl_es_1299486836565",
    "urn:ngsi-ld:Label:xl_fa_1299486836584",
    "urn:ngsi-ld:Label:xl_fr_1299486836605",
    "urn:ngsi-ld:Label:xl_hi_1299486836627",
    "urn:ngsi-ld:Label:xl_hu_1299486836652",
    "urn:ngsi-ld:Label:xl_it_1299486836677",
    "urn:ngsi-ld:Label:xl_ja_1299486836705",
    "urn:ngsi-ld:Label:xl_ka_dcd56529",
    "urn:ngsi-ld:Label:xl_ko_1299486836735",
    "urn:ngsi-ld:Label:xl_lo_1299486836767",
    "urn:ngsi-ld:Label:xl_ms_1310523931040",
    "urn:ngsi-ld:Label:xl_nb_129df745",
    "urn:ngsi-ld:Label:xl_pl_1299486836799",
    "urn:ngsi-ld:Label:xl_pt-BR_d498aae2",
    "urn:ngsi-ld:Label:xl_pt_1299486836834",
    "urn:ngsi-ld:Label:xl_ro_6078e386",
    "urn:ngsi-ld:Label:xl_ru_1299486836870",
    "urn:ngsi-ld:Label:xl_sk_1299486836907",
    "urn:ngsi-ld:Label:xl_sv_47637fc0",
    "urn:ngsi-ld:Label:xl_sw_a74cc04d",
    "urn:ngsi-ld:Label:xl_th_1299486836945",
    "urn:ngsi-ld:Label:xl_tr_8373_1321792061025",
    "urn:ngsi-ld:Label:xl_zh_1299486836985"
  ],
  "altLabel": {
    "en": [
      "wheats"
    ],
    "fr": [
      "froment"
    ],
    "tr": [
      "ekin"
    ]
  },
  "skosxl:altLabel": [
    "urn:ngsi-ld:Label:xl-466c1dc2-474c-4abe-bc33-0ff3ed03bded",
    "urn:ngsi-ld:Label:xl_en_1299486836341",
    "urn:ngsi-ld:Label:xl_fr_1299486837083"
  ],
  "broader": [
    "urn:ngsi-ld:Concept:c_1474"
  ],
  "narrower": [
    "urn:ngsi-ld:Concept:c_11456",
    "urn:ngsi-ld:Concept:c_14386"
  ],
  "modified": "2025-12-19T10:28:04",
  "inScheme": [
    "urn:ngsi-ld:ConceptScheme:agrovoc"
  ],
  "created": "2011-11-20T20:27:41Z",
  "exactMatch": [
    "http://metadata.un.org/thesaurus/1007002",
    "http://opendata.inrae.fr/thesaurusINRAE/c_3059",
    "http://zbw.eu/stw/descriptor/14098-1",
    "https://d-nb.info/gnd/4065287-7"
  ],
  "definition": [
    {
      "value": "القمح المشاع والقاسي هما النوعان الرئيسيان. الأصناف الرئيسية للقمح المشاع هي الربيعي والشتوي، الصلب والطري، الأحمر والأبيض. يستعمل القمح أساسا لتغذية الإنسان، خاصة على شكل خبز ومَعكَرونة وبيتزا. يُستعمل في البلدان المتطورة 35 %تقريبا من مجموع الإمدادات لغرض تغذية الحيوان. من ناحية أخرى، وعلى الصعيد العالمي، تمثل السعرات الحرارية من القمح 18 %تقريبا من مجموع السعرات الحرارية المتوفرة لاستهلاك الإنسان.",
      "language": "ar",
      "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
      "created": "2025-12-19T10:28:04"
    },
    {
      "value": "It is the grains obtained from varieties of the species Triticum aestivum L. Common and durum wheat are the main types. The main varieties of common wheat are spring and winter, hard and soft, and red and white. Wheat is used mainly for human food, particularly in the form of bread, macaroni and pizza. In developed countries about 35% of total supply is used for feed. At world level, however, calories from wheat account for about 19% of total calories available for human consumption.",
      "language": "en",
      "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
      "created": "2025-12-19T10:26:33"
    },
    {
      "value": "Es el grano obtenido de las variedades de la especie Triticum aestivum L. Los principales tipos son el trigo común y el trigo duro. Las principales variedades del primer tipo son el trigo de primavera y el de invierno, el duro y el blando, el rojo y el blanco. El trigo se utiliza sobre todo como alimento humano, particularmente en forma de pan, pasta alimenticia y pizza. En países desarrollados, alrededor del 35 por ciento de la producción se utiliza como alimento para animales. Sin embargo, a nivel mundial las calorías procedentes del trigo constituyen alrededor del 19 por ciento del total de las calorías disponibles para consumo humano.",
      "language": "es",
      "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
      "created": "2025-12-19T10:27:01"
    },
    {
      "value": "C'est constitué de grains provenant des variétés de l’espèce Triticum aestivum L. Les principaux types sont le blé tendre et le blé dur. Les principales variétés sont les variétés de printemps et d’hiver, les blés de force et ceux ayant une moindre force boulangère et les blés rouge et blanc. Le blé est essentiellement utilisé en alimentation humaine, notamment sous la forme de pain, de macaroni et de pizza. Dans les pays développés, près de 35 % de la production mondiale est utilisée pour l’alimentation animale. Au niveau mondial, cependant, les calories fournies par le blé représentent près de 19 % du nombre total de calories disponibles pour la consommation humaine.",
      "language": "fr",
      "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
      "created": "2025-12-19T10:27:23"
    },
    {
      "value": "Buğdaygiller familyasından, %13 protein içeriği ile insan beslenmesinde en önemli bitkisel protein kaynağını oluşturan, tek yıllık otsu bitki cinsi.",
      "language": "tr",
      "source": "http://terim.tuba.gov.tr/",
      "created": "2024-03-25T13:32:12"
    },
    {
      "value": "小麦属有多个种,分别为普通小麦(T. aestivum),硬粒小麦(T. durum)和斯佩耳特小麦(T. spelta)。 普通小麦和硬粒小麦为小麦的两种主要类型。普通小麦的主要品种包括冬春小麦，软质和硬质小麦，以及红色和白色小麦。小麦主要用人类食物，尤其以面包、通心面和比萨饼的形式食用。在发达国家，大约小麦总产量的35%都用作饲料。然而，世界上小麦所提供的热量大约占人类所消耗总热量的19%。",
      "language": "zh",
      "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
      "created": "2025-12-19T10:27:50"
    }
  ],
  "isIncludedIn": [
    "urn:ngsi-ld:Concept:c_30cb8ca3"
  ],
  "isProducedBy": [
    "urn:ngsi-ld:Concept:c_7337",
    "urn:ngsi-ld:Concept:c_7950",
    "urn:ngsi-ld:Concept:c_8412",
    "urn:ngsi-ld:Concept:c_acb41f25",
    "urn:ngsi-ld:Concept:c_e87805fe"
  ],
  "isSourceOf": [
    "urn:ngsi-ld:Concept:c_019ee1cc",
    "urn:ngsi-ld:Concept:c_25511"
  ],
  "sameAs": "http://aims.fao.org/aos/agrovoc/c_8373",
  "source": "AGROVOC release 2026-11-05, record http://aims.fao.org/aos/agrovoc/c_8373 retrieved from the AGROVOC SPARQL endpoint https://agrovoc.fao.org/sparql (FAO, CC-BY-4.0)",
  "dataProvider": "FAO AGROVOC",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/agrovoc/models/Concept/context.jsonld"
  ]
}
```

</details>

#### Concept NGSI-LD normalized Example

Here is an example of a Concept in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Concept:c_8373",
  "type": "Concept",
  "prefLabel": {
    "type": "Property",
    "value": {
      "ar": "حنطة",
      "be": "пшаніца (зерне)",
      "cs": "pšenice",
      "da": "hvede",
      "de": "Weizen",
      "en": "wheat",
      "es": "Trigo",
      "fa": "گندم‌ها",
      "fr": "blé",
      "hi": "गेहूँ",
      "hu": "búza",
      "it": "Grani (cereali)",
      "ja": "コムギ",
      "ka": "ხორბალი (მარცვალი)",
      "ko": "밀",
      "lo": "ເຂົ້າສາລີ",
      "ms": "Gandum",
      "nb": "hvete",
      "pl": "Pszenica (ziarno)",
      "pt": "trigo",
      "pt-BR": "trigo",
      "ro": "grâu",
      "ru": "пшеница (зерно)",
      "sk": "pšenice",
      "sv": "vete",
      "sw": "ngano",
      "th": "ข้าวสาลี",
      "tr": "buğday",
      "zh": "小麦"
    }
  },
  "skosxl:prefLabel": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Label:xl_ar_1299486836289",
      "urn:ngsi-ld:Label:xl_be_2fb76050",
      "urn:ngsi-ld:Label:xl_cs_1299486836304",
      "urn:ngsi-ld:Label:xl_da_2609de05",
      "urn:ngsi-ld:Label:xl_de_1299486836321",
      "urn:ngsi-ld:Label:xl_en_f5003f79",
      "urn:ngsi-ld:Label:xl_es_1299486836565",
      "urn:ngsi-ld:Label:xl_fa_1299486836584",
      "urn:ngsi-ld:Label:xl_fr_1299486836605",
      "urn:ngsi-ld:Label:xl_hi_1299486836627",
      "urn:ngsi-ld:Label:xl_hu_1299486836652",
      "urn:ngsi-ld:Label:xl_it_1299486836677",
      "urn:ngsi-ld:Label:xl_ja_1299486836705",
      "urn:ngsi-ld:Label:xl_ka_dcd56529",
      "urn:ngsi-ld:Label:xl_ko_1299486836735",
      "urn:ngsi-ld:Label:xl_lo_1299486836767",
      "urn:ngsi-ld:Label:xl_ms_1310523931040",
      "urn:ngsi-ld:Label:xl_nb_129df745",
      "urn:ngsi-ld:Label:xl_pl_1299486836799",
      "urn:ngsi-ld:Label:xl_pt-BR_d498aae2",
      "urn:ngsi-ld:Label:xl_pt_1299486836834",
      "urn:ngsi-ld:Label:xl_ro_6078e386",
      "urn:ngsi-ld:Label:xl_ru_1299486836870",
      "urn:ngsi-ld:Label:xl_sk_1299486836907",
      "urn:ngsi-ld:Label:xl_sv_47637fc0",
      "urn:ngsi-ld:Label:xl_sw_a74cc04d",
      "urn:ngsi-ld:Label:xl_th_1299486836945",
      "urn:ngsi-ld:Label:xl_tr_8373_1321792061025",
      "urn:ngsi-ld:Label:xl_zh_1299486836985"
    ]
  },
  "altLabel": {
    "type": "Property",
    "value": {
      "en": [
        "wheats"
      ],
      "fr": [
        "froment"
      ],
      "tr": [
        "ekin"
      ]
    }
  },
  "skosxl:altLabel": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Label:xl-466c1dc2-474c-4abe-bc33-0ff3ed03bded",
      "urn:ngsi-ld:Label:xl_en_1299486836341",
      "urn:ngsi-ld:Label:xl_fr_1299486837083"
    ]
  },
  "broader": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Concept:c_1474"
    ]
  },
  "narrower": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Concept:c_11456",
      "urn:ngsi-ld:Concept:c_14386"
    ]
  },
  "modified": {
    "type": "Property",
    "value": "2025-12-19T10:28:04"
  },
  "inScheme": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:ConceptScheme:agrovoc"
    ]
  },
  "created": {
    "type": "Property",
    "value": "2011-11-20T20:27:41Z"
  },
  "exactMatch": {
    "type": "Relationship",
    "object": [
      "http://metadata.un.org/thesaurus/1007002",
      "http://opendata.inrae.fr/thesaurusINRAE/c_3059",
      "http://zbw.eu/stw/descriptor/14098-1",
      "https://d-nb.info/gnd/4065287-7"
    ]
  },
  "definition": {
    "type": "Property",
    "value": [
      {
        "value": "القمح المشاع والقاسي هما النوعان الرئيسيان. الأصناف الرئيسية للقمح المشاع هي الربيعي والشتوي، الصلب والطري، الأحمر والأبيض. يستعمل القمح أساسا لتغذية الإنسان، خاصة على شكل خبز ومَعكَرونة وبيتزا. يُستعمل في البلدان المتطورة 35 %تقريبا من مجموع الإمدادات لغرض تغذية الحيوان. من ناحية أخرى، وعلى الصعيد العالمي، تمثل السعرات الحرارية من القمح 18 %تقريبا من مجموع السعرات الحرارية المتوفرة لاستهلاك الإنسان.",
        "language": "ar",
        "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
        "created": "2025-12-19T10:28:04"
      },
      {
        "value": "It is the grains obtained from varieties of the species Triticum aestivum L. Common and durum wheat are the main types. The main varieties of common wheat are spring and winter, hard and soft, and red and white. Wheat is used mainly for human food, particularly in the form of bread, macaroni and pizza. In developed countries about 35% of total supply is used for feed. At world level, however, calories from wheat account for about 19% of total calories available for human consumption.",
        "language": "en",
        "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
        "created": "2025-12-19T10:26:33"
      },
      {
        "value": "Es el grano obtenido de las variedades de la especie Triticum aestivum L. Los principales tipos son el trigo común y el trigo duro. Las principales variedades del primer tipo son el trigo de primavera y el de invierno, el duro y el blando, el rojo y el blanco. El trigo se utiliza sobre todo como alimento humano, particularmente en forma de pan, pasta alimenticia y pizza. En países desarrollados, alrededor del 35 por ciento de la producción se utiliza como alimento para animales. Sin embargo, a nivel mundial las calorías procedentes del trigo constituyen alrededor del 19 por ciento del total de las calorías disponibles para consumo humano.",
        "language": "es",
        "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
        "created": "2025-12-19T10:27:01"
      },
      {
        "value": "C'est constitué de grains provenant des variétés de l’espèce Triticum aestivum L. Les principaux types sont le blé tendre et le blé dur. Les principales variétés sont les variétés de printemps et d’hiver, les blés de force et ceux ayant une moindre force boulangère et les blés rouge et blanc. Le blé est essentiellement utilisé en alimentation humaine, notamment sous la forme de pain, de macaroni et de pizza. Dans les pays développés, près de 35 % de la production mondiale est utilisée pour l’alimentation animale. Au niveau mondial, cependant, les calories fournies par le blé représentent près de 19 % du nombre total de calories disponibles pour la consommation humaine.",
        "language": "fr",
        "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
        "created": "2025-12-19T10:27:23"
      },
      {
        "value": "Buğdaygiller familyasından, %13 protein içeriği ile insan beslenmesinde en önemli bitkisel protein kaynağını oluşturan, tek yıllık otsu bitki cinsi.",
        "language": "tr",
        "source": "http://terim.tuba.gov.tr/",
        "created": "2024-03-25T13:32:12"
      },
      {
        "value": "小麦属有多个种,分别为普通小麦(T. aestivum),硬粒小麦(T. durum)和斯佩耳特小麦(T. spelta)。 普通小麦和硬粒小麦为小麦的两种主要类型。普通小麦的主要品种包括冬春小麦，软质和硬质小麦，以及红色和白色小麦。小麦主要用人类食物，尤其以面包、通心面和比萨饼的形式食用。在发达国家，大约小麦总产量的35%都用作饲料。然而，世界上小麦所提供的热量大约占人类所消耗总热量的19%。",
        "language": "zh",
        "hasSource": "CODEX STAN 199-1995, FAO, 1995 http://www.fao.org/fao-who-codexalimentarius/",
        "created": "2025-12-19T10:27:50"
      }
    ]
  },
  "isIncludedIn": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Concept:c_30cb8ca3"
    ]
  },
  "isProducedBy": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Concept:c_7337",
      "urn:ngsi-ld:Concept:c_7950",
      "urn:ngsi-ld:Concept:c_8412",
      "urn:ngsi-ld:Concept:c_acb41f25",
      "urn:ngsi-ld:Concept:c_e87805fe"
    ]
  },
  "isSourceOf": {
    "type": "Relationship",
    "object": [
      "urn:ngsi-ld:Concept:c_019ee1cc",
      "urn:ngsi-ld:Concept:c_25511"
    ]
  },
  "sameAs": {
    "type": "Relationship",
    "object": "http://aims.fao.org/aos/agrovoc/c_8373"
  },
  "source": {
    "type": "Property",
    "value": "AGROVOC release 2026-11-05, record http://aims.fao.org/aos/agrovoc/c_8373 retrieved from the AGROVOC SPARQL endpoint https://agrovoc.fao.org/sparql (FAO, CC-BY-4.0)"
  },
  "dataProvider": {
    "type": "Property",
    "value": "FAO AGROVOC"
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/agrovoc/models/Concept/context.jsonld"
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
