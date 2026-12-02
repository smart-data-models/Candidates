<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: FoodBeverageTobaccoProduct
==================================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A food, beverage or tobacco product. (GS1 Web Vocabulary 1.18 class gs1:FoodBeverageTobaccoProduct, with the properties of its subclasses Beverage, FruitsVegetables, MeatPoultry, MilkButterCreamYogurtCheeseEggsSubstitutes, Seafood. Property names verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'FoodBeverageTobaccoProduct'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `gs1Class[array]`: Not a GS1 term (Smart Data Models addition): the GS1 class of the product, FoodBeverageTobaccoProduct or one of its subclasses (Beverage, FruitsVegetables, MeatPoultry, MilkButterCreamYogurtCheeseEggsSubstitutes, Seafood), whose properties are folded into this model. Stands for rdf:type.
- `additionalProductClassification[*]`: Relates to a set of additional product classification details. Model: [https://ref.gs1.org/voc/additionalProductClassification](https://ref.gs1.org/voc/additionalProductClassification)
- `additionalProductDescription[object]`: Additional variants necessary to communicate to the industry to help define the product. Multiple variants can be established for each GTIN for e.g. Style, Colour, and Fragrance. Model: [https://ref.gs1.org/voc/additionalProductDescription](https://ref.gs1.org/voc/additionalProductDescription)
- `additive[*]`: Relates to details about any additives that a product may contain. Model: [https://ref.gs1.org/voc/additive](https://ref.gs1.org/voc/additive)
- `allergenSpecificationAgency[object]`: The agency or other organization that defines or manages the criteria for allergen containment. Model: [https://ref.gs1.org/voc/allergenSpecificationAgency](https://ref.gs1.org/voc/allergenSpecificationAgency)
- `allergenSpecificationName[object]`: Free text field containing the name and version of the regulation or standard that defines the criteria of allergen containment. Model: [https://ref.gs1.org/voc/allergenSpecificationName](https://ref.gs1.org/voc/allergenSpecificationName)
- `allergenStatement[object]`: Textual description of the presence or absence of allergens as governed by local rules and regulations, specified as one string. Model: [https://ref.gs1.org/voc/allergenStatement](https://ref.gs1.org/voc/allergenStatement)
- `audioFile[*]`: Link to a file containing an audio clip which is relevant to the product. Examples are commercials, or instructional/ how to use audio files. Model: [https://ref.gs1.org/voc/audioFile](https://ref.gs1.org/voc/audioFile)
- `authenticity[*]`: Links to details of covert/overt security markings that may be used to check authenticity of a product instance. Model: [https://ref.gs1.org/voc/authenticity](https://ref.gs1.org/voc/authenticity)
- `awardPrize[*]`: An award or prize given to the product. Model: [https://ref.gs1.org/voc/awardPrize](https://ref.gs1.org/voc/awardPrize)
- `bestBeforeDate[date]`: Best before date on the label or package signifies the end of the period under which the product will retain specific quality attributes or claims even though the product may continue to retain positive quality attributes after this date. Best before date is primarily used for consumer information and may be a regulatory requirement. Model: [https://ref.gs1.org/voc/bestBeforeDate](https://ref.gs1.org/voc/bestBeforeDate)
- `biotinPerNutrientBasis[*]`: Biotin Acid per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/biotinPerNutrientBasis](https://ref.gs1.org/voc/biotinPerNutrientBasis)
- `brand[*]`: The brand of the product that appears on the consumer package. Model: [https://ref.gs1.org/voc/brand](https://ref.gs1.org/voc/brand)
- `brandOwner[*]`: The brand owner of the product. The organization that is responsible for allocating the GTIN to the product. Points to Organization entities. Model: [https://ref.gs1.org/voc/brandOwner](https://ref.gs1.org/voc/brandOwner)
- `calciumPerNutrientBasis[*]`: Calcium per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/calciumPerNutrientBasis](https://ref.gs1.org/voc/calciumPerNutrientBasis)
- `carbohydratesPerNutrientBasis[*]`: Carbohydrates per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/carbohydratesPerNutrientBasis](https://ref.gs1.org/voc/carbohydratesPerNutrientBasis)
- `chloridePerNutrientBasis[*]`: Chloride per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/chloridePerNutrientBasis](https://ref.gs1.org/voc/chloridePerNutrientBasis)
- `cholesterolPerNutrientBasis[*]`: Cholesterol per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/cholesterolPerNutrientBasis](https://ref.gs1.org/voc/cholesterolPerNutrientBasis)
- `chromiumPerNutrientBasis[*]`: Chromium per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/chromiumPerNutrientBasis](https://ref.gs1.org/voc/chromiumPerNutrientBasis)
- `colourCode[*]`: Relates to a set of details about the colour code for a product. Model: [https://ref.gs1.org/voc/colourCode](https://ref.gs1.org/voc/colourCode)
- `colourDescription[object]`: A description of the colour of an object. Model: [https://ref.gs1.org/voc/colourDescription](https://ref.gs1.org/voc/colourDescription)
- `compulsoryAdditionalInformation[*]`: The legally required/compulsory additional label information as stated on the product packaging or label. Model: [https://ref.gs1.org/voc/compulsoryAdditionalInformation](https://ref.gs1.org/voc/compulsoryAdditionalInformation)
- `consumerHandlingStorage[*]`: Link to a website, file, or image containing the manufacturer's recommendations for how the consumer or end user should store and handle the product. Model: [https://ref.gs1.org/voc/consumerHandlingStorage](https://ref.gs1.org/voc/consumerHandlingStorage)
- `consumerPackageDisclaimer[object]`: Additional information that should be used in advertising and in displaying. Model: [https://ref.gs1.org/voc/consumerPackageDisclaimer](https://ref.gs1.org/voc/consumerPackageDisclaimer)
- `consumerProductVariant[string]`: The consumer product variant may be used to distinguish one variant of a retail consumer trade item from another if the change does not require the allocation of a different Global Trade Item Number (per the GTIN Management Standard), but communication between trading partners is required to support consumers. The brand owner is responsible for assigning the consumer product variant. Model: [https://ref.gs1.org/voc/consumerProductVariant](https://ref.gs1.org/voc/consumerProductVariant)
- `consumerRecyclingInstructions[object]`: Expresses in text the consumer recycling instructions which are normally held on the label or accompanying the product. Instructions may refer to the 'how' the consumer is supposed to sort the product and packaging materials for recycling. Model: [https://ref.gs1.org/voc/consumerRecyclingInstructions](https://ref.gs1.org/voc/consumerRecyclingInstructions)
- `consumerSafetyInformation[object]`: Information on consumer safety regarding the product. Model: [https://ref.gs1.org/voc/consumerSafetyInformation](https://ref.gs1.org/voc/consumerSafetyInformation)
- `consumerSalesCondition[*]`: A code indicating restrictions imposed on the product regarding how it can be sold to the consumer for example Prescription Required. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/consumerSalesCondition](https://ref.gs1.org/voc/consumerSalesCondition)
- `consumerStorageInstructions[object]`: Expresses in text the consumer storage instructions of a product which are normally held on the label or accompanying the product. This information may or may not be labelled on the pack. Model: [https://ref.gs1.org/voc/consumerStorageInstructions](https://ref.gs1.org/voc/consumerStorageInstructions)
- `consumerUsageInstructions[object]`: Free text containing the usage instructions of a product, which are normally held on the label or accompanying the product. This information may or may not be labelled on the pack. Model: [https://ref.gs1.org/voc/consumerUsageInstructions](https://ref.gs1.org/voc/consumerUsageInstructions)
- `copperPerNutrientBasis[*]`: Copper per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/copperPerNutrientBasis](https://ref.gs1.org/voc/copperPerNutrientBasis)
- `countryOfAssembly[*]`: The place where product is assembled. Model: [https://ref.gs1.org/voc/countryOfAssembly](https://ref.gs1.org/voc/countryOfAssembly)
- `countryOfLastProcessing[*]`: The place where the product or ingredient was last processed and tested before importation. Model: [https://ref.gs1.org/voc/countryOfLastProcessing](https://ref.gs1.org/voc/countryOfLastProcessing)
- `countryOfOrigin[*]`: Code indicating the country of origin of the product. Model: [https://ref.gs1.org/voc/countryOfOrigin](https://ref.gs1.org/voc/countryOfOrigin)
- `countryOfOriginStatement[object]`: A description of the geographic area the item may have originated from or has been processed. Model: [https://ref.gs1.org/voc/countryOfOriginStatement](https://ref.gs1.org/voc/countryOfOriginStatement)
- `customerSupportCentre[*]`: The organization which provides product support to the trading partner organization to which merchandise is sold. Points to Organization entities. Model: [https://ref.gs1.org/voc/customerSupportCentre](https://ref.gs1.org/voc/customerSupportCentre)
- `dependentProprietaryProduct[*]`: Dependent products are products which are required to make the current product functional. Points to Product entities. Model: [https://ref.gs1.org/voc/dependentProprietaryProduct](https://ref.gs1.org/voc/dependentProprietaryProduct)
- `descriptiveSize[object]`: An alphanumeric size factor the brand owner wishes to communicate to the consumer. IE Jumbo, Capri, Full Length, Maxi. Model: [https://ref.gs1.org/voc/descriptiveSize](https://ref.gs1.org/voc/descriptiveSize)
- `dietCode[*]`: Links to multiple pairs of gs1:DietTypeCode and diet type sub code (free-form text string). Model: [https://ref.gs1.org/voc/dietCode](https://ref.gs1.org/voc/dietCode)
- `dietTypeDescription[object]`: Free text for indication of diet not stated in the list of diets. Model: [https://ref.gs1.org/voc/dietTypeDescription](https://ref.gs1.org/voc/dietTypeDescription)
- `drainedWeight[object]`: The weight of the product when drained of its liquid. For example 225 GRM, Jar of pickles in vinegar. Model: [https://ref.gs1.org/voc/drainedWeight](https://ref.gs1.org/voc/drainedWeight)
  - `unitCode[string]`: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
  - `value[number]`: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
- `dueDate[date]`: The date by which an invoice should be paid. This data element represents an attribute of a payment slip reference number, AI (8020), and a Global Location Number (GLN) of the invoicing party. Model: [https://ref.gs1.org/voc/dueDate](https://ref.gs1.org/voc/dueDate)
- `energyFromFatPerNutrientBasis[*]`: Energy from Fat per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/energyFromFatPerNutrientBasis](https://ref.gs1.org/voc/energyFromFatPerNutrientBasis)
- `energyPerNutrientBasis[*]`: Energy Per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/energyPerNutrientBasis](https://ref.gs1.org/voc/energyPerNutrientBasis)
- `equivalentProduct[*]`: A product which can be substituted for the product based on supplier-defined functional equivalence to the product. Points to Product entities. Model: [https://ref.gs1.org/voc/equivalentProduct](https://ref.gs1.org/voc/equivalentProduct)
- `expirationDate[date]`: The expiration date is the date that determines the limit of consumption or use of a product/coupon. Its meaning is determined based on the trade item context (e.g., for food, the date will indicate the possibility of a direct health risk resulting from use of the product after the date, for pharmaceutical products, it will indicate the possibility of an indirect health risk resulting from the ineffectiveness of the product after the date). It is often referred to as 'use by date' or 'maximum durability date'. Model: [https://ref.gs1.org/voc/expirationDate](https://ref.gs1.org/voc/expirationDate)
- `expirationDateTime[date-time]`: The manufacturer determines the expiration date and time, which is relevant only for short duration and for items that will not be sent on long distances and not outside of the time zone. A typical application of AI (7003) is in hospitals or public pharmacies for special, customised, products which may have a 'life duration' shorter than one single day. The life duration varies according the pharmaceutical substances used in the treatment. The precise expiration date and time is defined at the end of the manufacturing process, and can be barcoded on the product label as an attribute to the item's GTIN. Where there is no business requirement to express the expiration date to the nearest hour (or less), AI (17) Expiration date should be used. Model: [https://ref.gs1.org/voc/expirationDateTime](https://ref.gs1.org/voc/expirationDateTime)
- `fatPerNutrientBasis[*]`: Fat per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/fatPerNutrientBasis](https://ref.gs1.org/voc/fatPerNutrientBasis)
- `fibrePerNutrientBasis[*]`: Fibre per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/fibrePerNutrientBasis](https://ref.gs1.org/voc/fibrePerNutrientBasis)
- `firstFreezeDate[date]`: The first freeze date is applicable to products that are frozen directly after slaughtering, harvesting, catching or after initial processing of the product. Examples include fresh meat, meat products or fishery products. The first freeze date is determined by the organisation conducting the freezing. Model: [https://ref.gs1.org/voc/firstFreezeDate](https://ref.gs1.org/voc/firstFreezeDate)
- `fluoridePerNutrientBasis[*]`: Fluoride per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/fluoridePerNutrientBasis](https://ref.gs1.org/voc/fluoridePerNutrientBasis)
- `folicAcidPerNutrientBasis[*]`: Folic Acid per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/folicAcidPerNutrientBasis](https://ref.gs1.org/voc/folicAcidPerNutrientBasis)
- `foodBeverageRefrigerationClaim[*]`: Identifies whether or not the product requires refrigeration. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/foodBeverageRefrigerationClaim](https://ref.gs1.org/voc/foodBeverageRefrigerationClaim)
- `foodBeverageTargetUse[*]`: The type of meal the food or beverage product is targeted to for example Breakfast. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/foodBeverageTargetUse](https://ref.gs1.org/voc/foodBeverageTargetUse)
- `functionalName[object]`: Describes use of the product or service by the consumer. Should help clarify the product classification associated with the GTIN. Model: [https://ref.gs1.org/voc/functionalName](https://ref.gs1.org/voc/functionalName)
- `geneticallyModifiedDeclaration[*]`: A statement of the presence or absence of genetically modified protein or DNA. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/geneticallyModifiedDeclaration](https://ref.gs1.org/voc/geneticallyModifiedDeclaration)
- `gpcCategoryCode[string]`: 8-digit code (GPC Brick Value) specifying a product category according to the GS1 Global Product Classification (GPC) standard. For more information see https://www.gs1.org/gpc. Model: [https://ref.gs1.org/voc/gpcCategoryCode](https://ref.gs1.org/voc/gpcCategoryCode)
- `gpcCategoryDescription[object]`: A description of the code specifying a product category according to the GS1 Global Product Classification (GPC) standard. Model: [https://ref.gs1.org/voc/gpcCategoryDescription](https://ref.gs1.org/voc/gpcCategoryDescription)
- `grossArea[object]`: The overall area of the item including packaging. This can be given using a number of different AI ranges that depend on the units in which the area is measured. Model: [https://ref.gs1.org/voc/grossArea](https://ref.gs1.org/voc/grossArea)
  - `unitCode[string]`: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
  - `value[number]`: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
- `grossVolume[object]`: The overall volume of the item including packaging. This can be given using a number of different AI ranges that depend on the units in which the volume is measured. Model: [https://ref.gs1.org/voc/grossVolume](https://ref.gs1.org/voc/grossVolume)
  - `unitCode[string]`: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
  - `value[number]`: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
- `grossWeight[object]`: Used to identify the gross weight of the product. The gross weight includes all packaging materials of the product. At pallet level the productGrossWeight includes the weight of the pallet itself. For example, 200 GRM, value - total pounds, total grams, etc. Model: [https://ref.gs1.org/voc/grossWeight](https://ref.gs1.org/voc/grossWeight)
  - `unitCode[string]`: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
  - `value[number]`: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
- `growingMethod[*]`: The process through which fresh produce is grown and cultivated. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/growingMethod](https://ref.gs1.org/voc/growingMethod)
- `gtin[string]`: A Global Trade Item Number (GTIN) is the 14 digit GS1 Identification Key used to identify products. The key comprises a GS1 Company Prefix followed by an Item Reference Number and a Check Digit. See https://www.gs1.org/gtin for more details. Model: [https://ref.gs1.org/voc/gtin](https://ref.gs1.org/voc/gtin)
- `harvestDate[date]`: The harvest date. For example, the harvest date can be the date when an animal was slaughtered or killed, a fish has been harvested, or a crop was harvested. This date is determined by the organisation conducting the harvesting. Different organisations may use more specific terminology when referring to their specific needs and use terms such as: Date of catch or slaughter date. Model: [https://ref.gs1.org/voc/harvestDate](https://ref.gs1.org/voc/harvestDate)
- `harvestDateEnd[date]`: The harvest end date. For example, the harvest end date can be the date when an animal was slaughtered or killed, a fish has been harvested, or a crop was harvested. This end date is determined by the organisation conducting the harvesting. Different organisations may use more specific terminology when referring to their specific needs and use terms such as: Date of catch or slaughter date. When referring to animals the date range refers to the whole animal and all meat or fish cuts derived from this animal. Model: [https://ref.gs1.org/voc/harvestDateEnd](https://ref.gs1.org/voc/harvestDateEnd)
- `harvestDateStart[date]`: The harvest start date. For example, the harvest start date can be the date when an animal was slaughtered or killed, a fish has been harvested, or a crop was harvested. This start date is determined by the organisation conducting the harvesting. Different organisations may use more specific terminology when referring to their specific needs and use terms such as: Date of catch or slaughter date. When referring to animals the date range refers to the whole animal and all meat or fish cuts derived from this animal. Model: [https://ref.gs1.org/voc/harvestDateStart](https://ref.gs1.org/voc/harvestDateStart)
- `hasAllergen[*]`: Relates to details about allergens. Model: [https://ref.gs1.org/voc/hasAllergen](https://ref.gs1.org/voc/hasAllergen)
- `hasBatchLotNumber[string]`: The batch or lot number associates an item with information the manufacturer considers relevant for traceability of the trade item to which the element string is applied. The data may refer to the trade item itself or to items contained. The number may be, for example, a production lot number, a shift number, a machine number, a time, or an internal production code. In cases where the same product is manufactured in different locations the brand owner and the manufacturer are responsible for ensuring the non-duplication of batch/lot numbers for a GTIN. For the re-use of batch/lot numbers with a GTIN, sector-specific constraints need to be considered. Model: [https://ref.gs1.org/voc/hasBatchLotNumber](https://ref.gs1.org/voc/hasBatchLotNumber)
- `hasSerialNumber[string]`: A serial number is assigned to an entity for its lifetime. When combined with a GTIN, a serial number uniquely identifies an individual item. The serial number field is alphanumeric and may include all characters contained in figure 7.11-1. The brand owner and the manufacturer are responsible for ensuring the non-duplication of serial numbers for a GTIN. For the re-use of serial numbers with a GTIN, sector-specific constraints need to be considered. Model: [https://ref.gs1.org/voc/hasSerialNumber](https://ref.gs1.org/voc/hasSerialNumber)
- `hasThirdPartyControlledSerialNumber[string]`: This identifier is assigned to an entity for its lifetime. When combined with a GTIN, a TPX uniquely identifies an individual item and forms a unit pack Unique Identifier (upUI) for tobacco traceability per EU 2018/574. The serial number field is alphanumeric and may include all characters contained in figure 7.11-1. The Third Party determines the TPX, but the TPX shall begin with the ID Issuer Unique Identification Code (UIC), followed by GS1 UIC Extension 1, and GS1 UIC Extension 2. Model: [https://ref.gs1.org/voc/hasThirdPartyControlledSerialNumber](https://ref.gs1.org/voc/hasThirdPartyControlledSerialNumber)
- `healthClaimDescription[object]`: A description of health claims according to regulations of the target market. Model: [https://ref.gs1.org/voc/healthClaimDescription](https://ref.gs1.org/voc/healthClaimDescription)
- `image[*]`: Link to a file containing a visual representation of the product. Model: [https://ref.gs1.org/voc/image](https://ref.gs1.org/voc/image)
- `includedAccessories[object]`: Any included object or device not part of the core product itself but which adds to its functionality or use. Model: [https://ref.gs1.org/voc/includedAccessories](https://ref.gs1.org/voc/includedAccessories)
- `ingredient[*]`: Links to information about ingredients of a specific Food/Beverage/Tobacco product. Model: [https://ref.gs1.org/voc/ingredient](https://ref.gs1.org/voc/ingredient)
- `ingredientOfConcern[object]`: Indicates a claim to an ingredient, considered to be a concern for regulatory or other reasons, and which is 'contained' within the product but may not need to specify the amount whether approximate, or an accurate measurement be given. Model: [https://ref.gs1.org/voc/ingredientOfConcern](https://ref.gs1.org/voc/ingredientOfConcern)
- `ingredientStatement[object]`: Information on the constituent ingredient make up of the product specified as one string. Model: [https://ref.gs1.org/voc/ingredientStatement](https://ref.gs1.org/voc/ingredientStatement)
- `inPackageDepth[*]`: The depth of the product in its packaging, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details. Model: [https://ref.gs1.org/voc/inPackageDepth](https://ref.gs1.org/voc/inPackageDepth)
- `inPackageDiameter[*]`: The measurement of the diameter of the product in its package at its largest point. For example, 165 MMT. Model: [https://ref.gs1.org/voc/inPackageDiameter](https://ref.gs1.org/voc/inPackageDiameter)
- `inPackageHeight[*]`: The height of the product in the package, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details. Model: [https://ref.gs1.org/voc/inPackageHeight](https://ref.gs1.org/voc/inPackageHeight)
- `inPackageWidth[*]`: The width of the product in the package, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details. Model: [https://ref.gs1.org/voc/inPackageWidth](https://ref.gs1.org/voc/inPackageWidth)
- `instructionsForUse[*]`: Link to a file containing the Instructions For Use. Model: [https://ref.gs1.org/voc/instructionsForUse](https://ref.gs1.org/voc/instructionsForUse)
- `iodinePerNutrientBasis[*]`: Iodine per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/iodinePerNutrientBasis](https://ref.gs1.org/voc/iodinePerNutrientBasis)
- `ironPerNutrientBasis[*]`: Iron per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/ironPerNutrientBasis](https://ref.gs1.org/voc/ironPerNutrientBasis)
- `irradiatedCode[*]`: Indicates if radiation has been applied to the product. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/irradiatedCode](https://ref.gs1.org/voc/irradiatedCode)
- `isInstant[*]`: Determines whether the product is instant. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isInstant](https://ref.gs1.org/voc/isInstant)
- `isProductRecalled[boolean]`: An indicator for the product to determine if the Manufacturer or Supplier has recalled the product. Model: [https://ref.gs1.org/voc/isProductRecalled](https://ref.gs1.org/voc/isProductRecalled)
- `isSliced[*]`: Determines whether the product comes pre-sliced. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isSliced](https://ref.gs1.org/voc/isSliced)
- `juiceContentPercent[number]`: The fruit juice content of the product expressed as a percentage. Model: [https://ref.gs1.org/voc/juiceContentPercent](https://ref.gs1.org/voc/juiceContentPercent)
- `jws[uri]`: A link to a JSON Web Signature. Model: [https://ref.gs1.org/voc/jws](https://ref.gs1.org/voc/jws)
- `magnesiumPerNutrientBasis[*]`: Magnesium per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/magnesiumPerNutrientBasis](https://ref.gs1.org/voc/magnesiumPerNutrientBasis)
- `manganesePerNutrientBasis[*]`: Manganese per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/manganesePerNutrientBasis](https://ref.gs1.org/voc/manganesePerNutrientBasis)
- `manufacturer[*]`: The organization that produces the item. Points to Organization entities. Model: [https://ref.gs1.org/voc/manufacturer](https://ref.gs1.org/voc/manufacturer)
- `manufacturersWarranty[*]`: The warranty associated with the product. Model: [https://ref.gs1.org/voc/manufacturersWarranty](https://ref.gs1.org/voc/manufacturersWarranty)
- `manufacturingPlant[*]`: A physical location consisting of one or more buildings with facilities for manufacturing. Points to Organization entities. Model: [https://ref.gs1.org/voc/manufacturingPlant](https://ref.gs1.org/voc/manufacturingPlant)
- `massPerUnitArea[object]`: The mass per unit area of the item. This can be given using a number of different AI ranges that depend on the units in which the mass and area are measured. Model: [https://ref.gs1.org/voc/massPerUnitArea](https://ref.gs1.org/voc/massPerUnitArea)
  - `unitCode[string]`: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
  - `value[number]`: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
- `molybdenumPerNutrientBasis[*]`: Molybdenum per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/molybdenumPerNutrientBasis](https://ref.gs1.org/voc/molybdenumPerNutrientBasis)
- `monounsaturatedFatPerNutrientBasis[*]`: Monounsaturated fat per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/monounsaturatedFatPerNutrientBasis](https://ref.gs1.org/voc/monounsaturatedFatPerNutrientBasis)
- `netArea[object]`: The net area of the item. This can be given using a number of different AI ranges that depend on the units in which the area is measured. Model: [https://ref.gs1.org/voc/netArea](https://ref.gs1.org/voc/netArea)
  - `unitCode[string]`: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
  - `value[number]`: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
- `netContent[object]`: The quantity of the product contained by a package, usually as claimed on the label. Indicates the net content of the total product. For fixed value products use the value claimed on the package, to avoid variable fill rate issue that arises with some product which are sold by volume or weight, and whose actual content may vary slightly from batch to batch. Model: [https://ref.gs1.org/voc/netContent](https://ref.gs1.org/voc/netContent)
  - `unitCode[string]`: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
  - `value[number]`: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
- `netWeight[object]`: Used to identify the net weight of the product. Net Weight excludes all packaging material, including the packaging material of all lower-level GTINs. Example:11.5 kgm. Model: [https://ref.gs1.org/voc/netWeight](https://ref.gs1.org/voc/netWeight)
  - `unitCode[string]`: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
  - `value[number]`: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
- `niacinPerNutrientBasis[*]`: Niacin per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/niacinPerNutrientBasis](https://ref.gs1.org/voc/niacinPerNutrientBasis)
- `numberOfServingsPerPackage[number]`: The total number of servings contained in the package. Model: [https://ref.gs1.org/voc/numberOfServingsPerPackage](https://ref.gs1.org/voc/numberOfServingsPerPackage)
- `numberOfServingsPerPackageMeasurementPrecision[*]`: Code indicating whether the number of servings per package is exact or approximate. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/numberOfServingsPerPackageMeasurementPrecision](https://ref.gs1.org/voc/numberOfServingsPerPackageMeasurementPrecision)
- `numberOfServingsRangeDescription[object]`: A free text field specifying a range for the number of servings contained in the package. Model: [https://ref.gs1.org/voc/numberOfServingsRangeDescription](https://ref.gs1.org/voc/numberOfServingsRangeDescription)
- `nutrientBasisQuantity[*]`: Quantity on which the nutrient information has been based; for example, per 100 grams. When specified, nutrientBasisQuantity establishes the basis for all contained nutrient records. Model: [https://ref.gs1.org/voc/nutrientBasisQuantity](https://ref.gs1.org/voc/nutrientBasisQuantity)
- `nutrientBasisQuantityType[*]`: The type of quantity specified in the nutrientBasisQuantity for example measurement, serving size, or container. This is used in conjunction with the nutrientBasisQuantity. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/nutrientBasisQuantityType](https://ref.gs1.org/voc/nutrientBasisQuantityType)
- `nutrientMeasurementPrecision[*]`: The Code indicating whether the specified nutrient content is exact or approximate. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/nutrientMeasurementPrecision](https://ref.gs1.org/voc/nutrientMeasurementPrecision)
- `nutritionalClaim[*]`: Code indicating a nutritional claim applicable to the product, for example FAT_FREE. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/nutritionalClaim](https://ref.gs1.org/voc/nutritionalClaim)
- `nutritionalClaimStatement[object]`: Free text field for any additional nutritional claims. Model: [https://ref.gs1.org/voc/nutritionalClaimStatement](https://ref.gs1.org/voc/nutritionalClaimStatement)
- `organicClaim[*]`: Relates to an organic claim about the product. Model: [https://ref.gs1.org/voc/organicClaim](https://ref.gs1.org/voc/organicClaim)
- `outOfPackageDepth[*]`: The depth of the product out of its packaging, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details. Model: [https://ref.gs1.org/voc/outOfPackageDepth](https://ref.gs1.org/voc/outOfPackageDepth)
- `outOfPackageDiameter[*]`: The measurement of the diameter of the product out of its package at its largest point. For example, 165 MMT. Model: [https://ref.gs1.org/voc/outOfPackageDiameter](https://ref.gs1.org/voc/outOfPackageDiameter)
- `outOfPackageHeight[*]`: The height of the product out of the package, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details. Model: [https://ref.gs1.org/voc/outOfPackageHeight](https://ref.gs1.org/voc/outOfPackageHeight)
- `outOfPackageWidth[*]`: The width of the product out of the package, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details. Model: [https://ref.gs1.org/voc/outOfPackageWidth](https://ref.gs1.org/voc/outOfPackageWidth)
- `packaging[*]`: Details on the packaging for a product including type, weight and materials. Model: [https://ref.gs1.org/voc/packaging](https://ref.gs1.org/voc/packaging)
- `packagingDate[date]`: The packaging date is the date when the goods were packed as determined by the packager. The date may refer to the trade item itself or to items contained. Model: [https://ref.gs1.org/voc/packagingDate](https://ref.gs1.org/voc/packagingDate)
- `packagingMarkedDietAllergenType[*]`: Indication of which dietary or allergen marks are on the package. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/packagingMarkedDietAllergenType](https://ref.gs1.org/voc/packagingMarkedDietAllergenType)
- `packagingMarkedFreeFrom[*]`: Indication of the food ingredients that the package is marked free from. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/packagingMarkedFreeFrom](https://ref.gs1.org/voc/packagingMarkedFreeFrom)
- `packagingMarkedLabelAccreditation[*]`: A marking that the product received recognition, endorsement, certification by following guidelines by the label issuing agency. This does not represent claims for regulatory purposes on products such as free from markings. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/packagingMarkedLabelAccreditation](https://ref.gs1.org/voc/packagingMarkedLabelAccreditation)
- `pantothenicAcidPerNutrientBasis[*]`: Pantothenic Acid per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/pantothenicAcidPerNutrientBasis](https://ref.gs1.org/voc/pantothenicAcidPerNutrientBasis)
- `phosphorusPerNutrientBasis[*]`: Phosphorus per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/phosphorusPerNutrientBasis](https://ref.gs1.org/voc/phosphorusPerNutrientBasis)
- `polyolsPerNutrientBasis[*]`: Polyols per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/polyolsPerNutrientBasis](https://ref.gs1.org/voc/polyolsPerNutrientBasis)
- `polyunsaturatedFatPerNutrientBasis[*]`: Polyunsaturated fat per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/polyunsaturatedFatPerNutrientBasis](https://ref.gs1.org/voc/polyunsaturatedFatPerNutrientBasis)
- `potassiumPerNutrientBasis[*]`: Potassium per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/potassiumPerNutrientBasis](https://ref.gs1.org/voc/potassiumPerNutrientBasis)
- `preparationInformation[*]`: Links to information about how to prepare a specific Food/Beverage/Tobacco product. Model: [https://ref.gs1.org/voc/preparationInformation](https://ref.gs1.org/voc/preparationInformation)
- `preservationTechnique[*]`: Code indicating the preservation technique used to preserve the product from deterioration, for example, BRINING. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/preservationTechnique](https://ref.gs1.org/voc/preservationTechnique)
- `primaryAlternateProduct[*]`: A product that is similar to the current product but is not exact match. Same form fit function, e.g. same product different colour, different package size, better quality. Points to Product entities. Model: [https://ref.gs1.org/voc/primaryAlternateProduct](https://ref.gs1.org/voc/primaryAlternateProduct)
- `productDescription[object]`: An understandable and useable description of a product using brand and other descriptors. This attribute is filled with as little abbreviation as possible, while keeping to a reasonable length. This should be a meaningful description of the product with full spelling to facilitate message processing. Retailers can use this description as the base to fully understand the brand, flavour, scent etc. of the specific product, in order to accurately create a product description as needed for their internal systems. Examples: XYZ Brand Base Invisible Solid Deodorant AP Stick Spring Breeze. Model: [https://ref.gs1.org/voc/productDescription](https://ref.gs1.org/voc/productDescription)
- `productFeatureBenefit[object]`: Element for consumer facing marketing content to describe the key features or benefits of the style suitable for display purposes. Model: [https://ref.gs1.org/voc/productFeatureBenefit](https://ref.gs1.org/voc/productFeatureBenefit)
- `productFormDescription[object]`: The physical form or shape of the product. Used, for example, in pharmaceutical industry to indicate the formulation of the product. Defines the form the product takes and is distinct from the form of the packaging. Model: [https://ref.gs1.org/voc/productFormDescription](https://ref.gs1.org/voc/productFormDescription)
- `productID[string]`: Additional means to the Global Trade Item Number to identify a product. Model: [https://ref.gs1.org/voc/productID](https://ref.gs1.org/voc/productID)
- `productionDate[date]`: The production date is the production or assembly date determined by the manufacturer. The date may refer to the trade item itself or to items contained. Model: [https://ref.gs1.org/voc/productionDate](https://ref.gs1.org/voc/productionDate)
- `productionDateTime[date-time]`: The date and time of production (or assembly). The date and time of production is determined by the manufacturer. The date and time may refer to the trade item itself or to the items contained. Model: [https://ref.gs1.org/voc/productionDateTime](https://ref.gs1.org/voc/productionDateTime)
- `productionVariantDescription[object]`: Free text assigned by the manufacturer to describe the production variant. Examples are: package series X, package series Y. Model: [https://ref.gs1.org/voc/productionVariantDescription](https://ref.gs1.org/voc/productionVariantDescription)
- `productionVariantEffectiveDateTime[date-time]`: The start date of a production variant. The variant applies to products having a date mark (a best before date or expiration date) on the package that comes on or after the effective date. Model: [https://ref.gs1.org/voc/productionVariantEffectiveDateTime](https://ref.gs1.org/voc/productionVariantEffectiveDateTime)
- `productMarketingMessage[object]`: Marketing message associated with the product. Consumer-friendly marketing detailed description of the product. Model: [https://ref.gs1.org/voc/productMarketingMessage](https://ref.gs1.org/voc/productMarketingMessage)
- `productName[object]`: Consumer friendly short description of the product suitable for compact presentation. Model: [https://ref.gs1.org/voc/productName](https://ref.gs1.org/voc/productName)
- `productRange[object]`: A name, used by a Brand Owner, that span multiple consumer categories or uses. E.g. (Waist Watchers). Model: [https://ref.gs1.org/voc/productRange](https://ref.gs1.org/voc/productRange)
- `productSustainabilityInfo[uri]`: This term has been deprecated. Please use gs1:sustainabilityInfo instead. Model: [https://ref.gs1.org/voc/productSustainabilityInfo](https://ref.gs1.org/voc/productSustainabilityInfo)
- `proteinPerNutrientBasis[*]`: Protein per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/proteinPerNutrientBasis](https://ref.gs1.org/voc/proteinPerNutrientBasis)
- `provenanceStatement[object]`: Free text description of the region or place the product originates from. This is to be specifically used to specify areas such as cities, mountain ranges, regions. Examples: Made in the Thuringen Mountains, Made in Paris, From the Napa Valley. Model: [https://ref.gs1.org/voc/provenanceStatement](https://ref.gs1.org/voc/provenanceStatement)
- `referencedFile[*]`: Link to a file or website containing additional information on product. Model: [https://ref.gs1.org/voc/referencedFile](https://ref.gs1.org/voc/referencedFile)
- `regulatedProductName[object]`: The prescribed, regulated or generic product name or denomination that describes the true nature of the product. For example for a food product in order to distinguish it from other foods according to country specific regulations. Model: [https://ref.gs1.org/voc/regulatedProductName](https://ref.gs1.org/voc/regulatedProductName)
- `reheatingClaim[*]`: Indicates, with reference to the product branding, labelling or packaging whether a food product which is ready to eat can be reheated if required prior to consumption. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/reheatingClaim](https://ref.gs1.org/voc/reheatingClaim)
- `replacedByProduct[*]`: The product which permanently replaces the current product. This product is sent in the record for the original item that is being replaced. Points to Product entities. Model: [https://ref.gs1.org/voc/replacedByProduct](https://ref.gs1.org/voc/replacedByProduct)
- `replacedProduct[*]`: Indicates the product identification of an item that is being permanently replaced by this product. Points to Product entities. Model: [https://ref.gs1.org/voc/replacedProduct](https://ref.gs1.org/voc/replacedProduct)
- `riboflavinPerNutrientBasis[*]`: Riboflavin per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/riboflavinPerNutrientBasis](https://ref.gs1.org/voc/riboflavinPerNutrientBasis)
- `saltPerNutrientBasis[*]`: Salt per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/saltPerNutrientBasis](https://ref.gs1.org/voc/saltPerNutrientBasis)
- `saturatedFatPerNutrientBasis[*]`: Saturated fat per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/saturatedFatPerNutrientBasis](https://ref.gs1.org/voc/saturatedFatPerNutrientBasis)
- `seleniumPerNutrientBasis[*]`: Selenium per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/seleniumPerNutrientBasis](https://ref.gs1.org/voc/seleniumPerNutrientBasis)
- `sellByDate[date]`: The date specified by the manufacturer as the last date the retailer is to offer the product for sale to the consumer. The product should not be merchandised after this date. Model: [https://ref.gs1.org/voc/sellByDate](https://ref.gs1.org/voc/sellByDate)
- `servingSize[*]`: Measurement value specifying the serving size in which the information per nutrient has been stated. Example: Per 100 GRM. Model: [https://ref.gs1.org/voc/servingSize](https://ref.gs1.org/voc/servingSize)
- `servingSizeDescription[object]`: A free text field specifying the serving size for which the nutrient information has been stated for example: per 1/3 cup (42 g). Model: [https://ref.gs1.org/voc/servingSizeDescription](https://ref.gs1.org/voc/servingSizeDescription)
- `servingSuggestion[object]`: Free text field for serving suggestion. Model: [https://ref.gs1.org/voc/servingSuggestion](https://ref.gs1.org/voc/servingSuggestion)
- `sizeCode[*]`: Links a product to one or more groupings of gs1:SizeCodeDetails representing the size value from a specified code list. Model: [https://ref.gs1.org/voc/sizeCode](https://ref.gs1.org/voc/sizeCode)
- `sodiumPerNutrientBasis[*]`: Sodium per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/sodiumPerNutrientBasis](https://ref.gs1.org/voc/sodiumPerNutrientBasis)
- `sourceAnimal[*]`: Code indicating the source of raw material used to produce the food product, for example a GOAT for milk. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/sourceAnimal](https://ref.gs1.org/voc/sourceAnimal)
- `starchPerNutrientBasis[*]`: Starch per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/starchPerNutrientBasis](https://ref.gs1.org/voc/starchPerNutrientBasis)
- `sugarsPerNutrientBasis[*]`: Sugars per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/sugarsPerNutrientBasis](https://ref.gs1.org/voc/sugarsPerNutrientBasis)
- `supplierSpecifiedMinimumConsumerStorageDays[integer]`: Represents the number of days between a product's sell by date and its use by date. Model: [https://ref.gs1.org/voc/supplierSpecifiedMinimumConsumerStorageDays](https://ref.gs1.org/voc/supplierSpecifiedMinimumConsumerStorageDays)
- `targetMarket[*]`: Relates to a set of target market details (product release date and associated countries). Model: [https://ref.gs1.org/voc/targetMarket](https://ref.gs1.org/voc/targetMarket)
- `thiaminPerNutrientBasis[*]`: Thiamin per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/thiaminPerNutrientBasis](https://ref.gs1.org/voc/thiaminPerNutrientBasis)
- `transFatPerNutrientBasis[*]`: Trans Fat per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/transFatPerNutrientBasis](https://ref.gs1.org/voc/transFatPerNutrientBasis)
- `variantDescription[object]`: Free text field used to identify the variant of the product. Variants are the distinguishing characteristics that differentiate products with the same brand and size including such things as the particular flavour, fragrance, taste. Model: [https://ref.gs1.org/voc/variantDescription](https://ref.gs1.org/voc/variantDescription)
- `vitaminAPerNutrientBasis[*]`: Vitamin A per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/vitaminAPerNutrientBasis](https://ref.gs1.org/voc/vitaminAPerNutrientBasis)
- `vitaminB12PerNutrientBasis[*]`: Vitamin B12 per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/vitaminB12PerNutrientBasis](https://ref.gs1.org/voc/vitaminB12PerNutrientBasis)
- `vitaminB6PerNutrientBasis[*]`: Vitamin B6 per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/vitaminB6PerNutrientBasis](https://ref.gs1.org/voc/vitaminB6PerNutrientBasis)
- `vitaminCPerNutrientBasis[*]`: Vitamin C per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/vitaminCPerNutrientBasis](https://ref.gs1.org/voc/vitaminCPerNutrientBasis)
- `vitaminDPerNutrientBasis[*]`: Vitamin D per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/vitaminDPerNutrientBasis](https://ref.gs1.org/voc/vitaminDPerNutrientBasis)
- `vitaminEPerNutrientBasis[*]`: Vitamin E per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/vitaminEPerNutrientBasis](https://ref.gs1.org/voc/vitaminEPerNutrientBasis)
- `vitaminKPerNutrientBasis[*]`: Vitamin K per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/vitaminKPerNutrientBasis](https://ref.gs1.org/voc/vitaminKPerNutrientBasis)
- `warningCopyDescription[object]`: Warning information is additional information that outlines special requirements, warning and caution information printed on the package. Model: [https://ref.gs1.org/voc/warningCopyDescription](https://ref.gs1.org/voc/warningCopyDescription)
- `zincPerNutrientBasis[*]`: Zinc per specified nutrient basis quantity. Model: [https://ref.gs1.org/voc/zincPerNutrientBasis](https://ref.gs1.org/voc/zincPerNutrientBasis)
- `alcoholicBeverageSubregion[object]`: A legally defined geographical region where the grapes for a wine were grown also known as an appellation. It is recommended to populate this property with an ISO 3166-2 code to indicate country and subdivision. Defined for the GS1 subclass Beverage (use with gs1Class Beverage). Model: [https://ref.gs1.org/voc/alcoholicBeverageSubregion](https://ref.gs1.org/voc/alcoholicBeverageSubregion)
- `beverageVintage[string]`: The year in which the majority of ingredients are harvested and/or the alcoholic beverage is produced. Determination as to whether the vintage year is the harvest date or production date is according to requirements in the Target Market. Defined for the GS1 subclass Beverage (use with gs1Class Beverage). Model: [https://ref.gs1.org/voc/beverageVintage](https://ref.gs1.org/voc/beverageVintage)
- `isCarbonated[*]`: Used to identify whether or not a beverage product is naturally effervescent or has been made effervescent by the addition of carbon dioxide gas. Defined for the GS1 subclass Beverage (use with gs1Class Beverage). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isCarbonated](https://ref.gs1.org/voc/isCarbonated)
- `isDecaffeinated[*]`: The descriptive term that is used by the product manufacturer to identify whether or not the product contains caffeine. Defined for the GS1 subclass Beverage (use with gs1Class Beverage). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isDecaffeinated](https://ref.gs1.org/voc/isDecaffeinated)
- `isFromConcentrate[*]`: Used to identify whether or not the product claims to be made from a concentrated formulation. Defined for the GS1 subclass Beverage (use with gs1Class Beverage). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isFromConcentrate](https://ref.gs1.org/voc/isFromConcentrate)
- `isVintage[*]`: Identifies whether the product makes claim to being vintage. Defined for the GS1 subclass Beverage (use with gs1Class Beverage). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isVintage](https://ref.gs1.org/voc/isVintage)
- `percentageOfAlcoholByVolume[number]`: The percentage of alcohol contained in product. Defined for the GS1 subclass Beverage (use with gs1Class Beverage). Model: [https://ref.gs1.org/voc/percentageOfAlcoholByVolume](https://ref.gs1.org/voc/percentageOfAlcoholByVolume)
- `sweetnessLevelOfAlcoholicBeverage[*]`: Indicates the descriptive term that is used by the product manufacturer to identify the sweetness of the alcoholic beverage. These are sometimes placed on a label. In some markets, the term is based on the amount of sugar content according to local regulation. Defined for the GS1 subclass Beverage (use with gs1Class Beverage). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/sweetnessLevelOfAlcoholicBeverage](https://ref.gs1.org/voc/sweetnessLevelOfAlcoholicBeverage)
- `vintner[object]`: The person hired by a winery or wine company who is responsible for many of the processes in the preparation, taste and quality of the wine produced. The science of wine making is referred to as oenology. The vintner is the oenologist. Defined for the GS1 subclass Beverage (use with gs1Class Beverage). Model: [https://ref.gs1.org/voc/vintner](https://ref.gs1.org/voc/vintner)
- `isPittedStoned[*]`: The descriptive term that is used by the product manufacturer to identify whether or not a fruit or vegetable product has been de-stoned or pitted prior to being offered for sale. Defined for the GS1 subclass FruitsVegetables (use with gs1Class FruitsVegetables). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isPittedStoned](https://ref.gs1.org/voc/isPittedStoned)
- `isSeedless[*]`: Determines whether the product is seedless as grown. Defined for the GS1 subclass FruitsVegetables (use with gs1Class FruitsVegetables). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isSeedless](https://ref.gs1.org/voc/isSeedless)
- `isShelledPeeled[*]`: The descriptive term that is used by the product manufacturer to identify whether or not the product or its contents have been shelled/peeled prior to being offered for sale. Defined for the GS1 subclass FruitsVegetables (use with gs1Class FruitsVegetables). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isShelledPeeled](https://ref.gs1.org/voc/isShelledPeeled)
- `isWashedReadyToEat[*]`: Determines whether product has been prewashed and is ready to eat. Defined for the GS1 subclass FruitsVegetables (use with gs1Class FruitsVegetables). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isWashedReadyToEat](https://ref.gs1.org/voc/isWashedReadyToEat)
- `maturationMethod[*]`: The method of maturity for the item for example tree ripened or jet fresh. Defined for the GS1 subclass FruitsVegetables (use with gs1Class FruitsVegetables). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/maturationMethod](https://ref.gs1.org/voc/maturationMethod)
- `anatomicalForm[*]`: Describes the meat product in terms of whether it is the whole animal or part of the animal which has been cut such as the muscle, bone, organ, or fat. Defined for the GS1 subclass MeatPoultry (use with gs1Class MeatPoultry). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/anatomicalForm](https://ref.gs1.org/voc/anatomicalForm)
- `bonelessClaim[*]`: The descriptive term that is used by the product manufacturer to identify whether the product makes a specific claim to contain no bones. Defined for the GS1 subclass MeatPoultry (use with gs1Class MeatPoultry). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/bonelessClaim](https://ref.gs1.org/voc/bonelessClaim)
- `meatPoultryType[object]`: The fish, meat, or poultry type for this food and beverage item. Defined for the GS1 subclass MeatPoultry (use with gs1Class MeatPoultry). Model: [https://ref.gs1.org/voc/meatPoultryType](https://ref.gs1.org/voc/meatPoultryType)
- `minimumMeatPoultryContent[*]`: The minimum amount of fish, meat or poultry contained in a food and beverage product expressed as a measurement. Defined for the GS1 subclass MeatPoultry (use with gs1Class MeatPoultry). Model: [https://ref.gs1.org/voc/minimumMeatPoultryContent](https://ref.gs1.org/voc/minimumMeatPoultryContent)
- `cheeseFirmness[*]`: The firmness of the cheese product for example EXTRA_HARD. Defined for the GS1 subclass MilkButterCreamYogurtCheeseEggsSubstitutes (use with gs1Class MilkButterCreamYogurtCheeseEggsSubstitutes). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/cheeseFirmness](https://ref.gs1.org/voc/cheeseFirmness)
- `cheeseMaturationPeriodDescription[object]`: A descriptive way to specify a date range as some cheeses are matured over a period of time, but not an exact period. For example 3 to 4 weeks, over 1 year etc. The term maturation is also known in other markets as Aged. Defined for the GS1 subclass MilkButterCreamYogurtCheeseEggsSubstitutes (use with gs1Class MilkButterCreamYogurtCheeseEggsSubstitutes). Model: [https://ref.gs1.org/voc/cheeseMaturationPeriodDescription](https://ref.gs1.org/voc/cheeseMaturationPeriodDescription)
- `fatInMilkContent[number]`: The percentage of fat contained in milk content of the product. Defined for the GS1 subclass MilkButterCreamYogurtCheeseEggsSubstitutes (use with gs1Class MilkButterCreamYogurtCheeseEggsSubstitutes). Model: [https://ref.gs1.org/voc/fatInMilkContent](https://ref.gs1.org/voc/fatInMilkContent)
- `fatpercentageInDryMatter[number]`: The amount of fat contained in the base product expressed in percentage. Defined for the GS1 subclass MilkButterCreamYogurtCheeseEggsSubstitutes (use with gs1Class MilkButterCreamYogurtCheeseEggsSubstitutes). Model: [https://ref.gs1.org/voc/fatpercentageInDryMatter](https://ref.gs1.org/voc/fatpercentageInDryMatter)
- `isHomogenised[*]`: A The indication whether or not the milk used was actively homogenised. The homogenisation of milk is a technical process in the dairy. The milk fat is milled to such an extent that further creaming is prevented. Defined for the GS1 subclass MilkButterCreamYogurtCheeseEggsSubstitutes (use with gs1Class MilkButterCreamYogurtCheeseEggsSubstitutes). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isHomogenised](https://ref.gs1.org/voc/isHomogenised)
- `isRindEdible[*]`: An indicator whether or not the cheese rind is edible. Some cheeses are coated in plastic or their surface is treated with other traditional substances to increase their shelf life. This can result in the rind no longer being edible. Defined for the GS1 subclass MilkButterCreamYogurtCheeseEggsSubstitutes (use with gs1Class MilkButterCreamYogurtCheeseEggsSubstitutes). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isRindEdible](https://ref.gs1.org/voc/isRindEdible)
- `sharpnessOfCheese[*]`: The descriptive term that is used by the product manufacturer to identify the sharpness of the taste of the product for example EXTRA_SHARP. Usually the longer the aging of the product, the sharper the taste. Defined for the GS1 subclass MilkButterCreamYogurtCheeseEggsSubstitutes (use with gs1Class MilkButterCreamYogurtCheeseEggsSubstitutes). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/sharpnessOfCheese](https://ref.gs1.org/voc/sharpnessOfCheese)
- `catchZone[object]`: Free text field describing the sea zone from which the product was caught in. Defined for the GS1 subclass Seafood (use with gs1Class Seafood). Model: [https://ref.gs1.org/voc/catchZone](https://ref.gs1.org/voc/catchZone)
- `fishType[object]`: The type of fish for example Sea bass. Defined for the GS1 subclass Seafood (use with gs1Class Seafood). Model: [https://ref.gs1.org/voc/fishType](https://ref.gs1.org/voc/fishType)
- `freshOrSeawaterFarmed[*]`: A code determining whether the fish originated from the sea or was farmed. Defined for the GS1 subclass Seafood (use with gs1Class Seafood). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/freshOrSeawaterFarmed](https://ref.gs1.org/voc/freshOrSeawaterFarmed)
- `minimumFishContent[*]`: The minimum amount of fish contained in a food and beverage product expressed as a measurement. Defined for the GS1 subclass Seafood (use with gs1Class Seafood). Model: [https://ref.gs1.org/voc/minimumFishContent](https://ref.gs1.org/voc/minimumFishContent)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `gs1Class`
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
FoodBeverageTobaccoProduct:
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
      - FoodBeverageTobaccoProduct
      description: NGSI-LD Entity type. It must be equal to 'FoodBeverageTobaccoProduct'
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
    gs1Class:
      type: array
      minItems: 1
      uniqueItems: true
      items:
        type: string
        enum:
        - FoodBeverageTobaccoProduct
        - Beverage
        - FruitsVegetables
        - MeatPoultry
        - MilkButterCreamYogurtCheeseEggsSubstitutes
        - Seafood
      description: 'Not a GS1 term (Smart Data Models addition): the GS1 class of the product, FoodBeverageTobaccoProduct or one of its subclasses (Beverage, FruitsVegetables, MeatPoultry, MilkButterCreamYogurtCheeseEggsSubstitutes, Seafood), whose properties are folded into this model. Stands for rdf:type.'
      x-ngsi:
        type: Property
    additionalProductClassification:
      anyOf:
      - additionalProductClassificationCode:
          type: string
          description: Code specifying the applied additional product classification scheme.
        additionalProductClassificationCodeDescription:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: A description related to the additional product classification code value.
        additionalProductClassificationValue:
          type: string
          description: Code specifying an additional product classification other than the GS1 Global Product Classification. The applied classification scheme is specified as additional information together with the classification value.
      - type: array
        items:
          type: object
          description: GS1 AdditionalProductClassificationDetails.
          properties:
            additionalProductClassificationCode:
              type: string
              description: Code specifying the applied additional product classification scheme.
            additionalProductClassificationCodeDescription:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: A description related to the additional product classification code value.
            additionalProductClassificationValue:
              type: string
              description: Code specifying an additional product classification other than the GS1 Global Product Classification. The applied classification scheme is specified as additional information together with the classification value.
      description: Relates to a set of additional product classification details
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/additionalProductClassification
    additionalProductDescription:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Additional variants necessary to communicate to the industry to help define the product. Multiple variants can be established for each GTIN for e.g. Style, Colour, and Fragrance .
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/additionalProductDescription
    additive:
      anyOf:
      - additiveLevelOfContainment:
          type: string
          enum:
          - gs1:LevelOfContainmentCode-CONTAINS
          - gs1:LevelOfContainmentCode-FREE_FROM
          - gs1:LevelOfContainmentCode-MAY_CONTAIN
          description: Code indicating the level of presence of the additive.
        additiveName:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: The name of any additive or genetic modification contained or not contained in the product .
      - type: array
        items:
          type: object
          description: GS1 AdditiveDetails.
          properties:
            additiveLevelOfContainment:
              type: string
              enum:
              - gs1:LevelOfContainmentCode-CONTAINS
              - gs1:LevelOfContainmentCode-FREE_FROM
              - gs1:LevelOfContainmentCode-MAY_CONTAIN
              description: Code indicating the level of presence of the additive.
            additiveName:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: The name of any additive or genetic modification contained or not contained in the product .
      description: Relates to details about any additives that a product may contain.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/additive
    allergenSpecificationAgency:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: The agency or other organization that defines or manages the criteria for allergen containment.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/allergenSpecificationAgency
    allergenSpecificationName:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Free text field containing the name and version of the regulation or standard that defines the criteria of allergen containment.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/allergenSpecificationName
    allergenStatement:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Textual description of the presence or absence of allergens as governed by local rules and regulations, specified as one string.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/allergenStatement
    audioFile:
      anyOf:
      - fileLanguageCode:
          type: string
          description: The specified language to which the digital asset is targeted. It is recommended to use the ISO 639-1 language code.
        filePixelHeight:
          type: integer
          description: The number of pixels along the vertical axis of the image.
        filePixelWidth:
          type: integer
          description: The number of pixels along the horizontal axis of the image.
        referencedFileEffectiveEndDateTime:
          type: string
          format: date-time
          description: The date upon which the target of this external link ceases to be effective for use.
        referencedFileEffectiveStartDateTime:
          type: string
          format: date-time
          description: The date upon which the target of this external link begins to be effective for use.
        referencedFileSize:
          anyOf:
          - type: object
            description: GS1 QuantitativeValue.
            properties:
              unitCode:
                type: string
                description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
              value:
                type: number
                description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          - type: array
            items:
              type: object
              description: GS1 QuantitativeValue.
              properties:
                unitCode:
                  type: string
                  description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                value:
                  type: number
                  description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          description: The size of the file as it is stored in an uncompressed format.
        referencedFileType:
          anyOf:
          - type: string
            enum:
            - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
            - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
            - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
            - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-AUDIO
            - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
            - gs1:ReferencedFileTypeCode-BARCODE
            - gs1:ReferencedFileTypeCode-CERTIFICATION
            - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
            - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
            - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
            - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
            - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
            - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
            - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
            - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
            - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
            - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-DOCUMENT
            - gs1:ReferencedFileTypeCode-DOP_SHEET
            - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
            - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
            - gs1:ReferencedFileTypeCode-ENERGY_LABEL
            - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
            - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
            - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
            - gs1:ReferencedFileTypeCode-IFU
            - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
            - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
            - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
            - gs1:ReferencedFileTypeCode-LOGO
            - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
            - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
            - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
            - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
            - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
            - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
            - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
            - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
            - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
            - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
            - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
            - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
            - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
            - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-PLANOGRAM
            - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
            - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
            - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
            - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
            - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
            - gs1:ReferencedFileTypeCode-QR_CODE
            - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
            - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
            - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
            - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
            - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
            - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
            - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
            - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
            - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
            - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
            - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
            - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
            - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
            - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
            - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
            - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
            - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
            - gs1:ReferencedFileTypeCode-VIDEO
            - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
            - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
            - gs1:ReferencedFileTypeCode-WEBSITE
            - gs1:ReferencedFileTypeCode-ZOOM_VIEW
            description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
              - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
              - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
              - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-AUDIO
              - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
              - gs1:ReferencedFileTypeCode-BARCODE
              - gs1:ReferencedFileTypeCode-CERTIFICATION
              - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
              - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
              - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
              - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
              - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
              - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
              - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
              - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
              - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
              - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-DOCUMENT
              - gs1:ReferencedFileTypeCode-DOP_SHEET
              - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
              - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
              - gs1:ReferencedFileTypeCode-ENERGY_LABEL
              - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
              - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
              - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
              - gs1:ReferencedFileTypeCode-IFU
              - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
              - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
              - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
              - gs1:ReferencedFileTypeCode-LOGO
              - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
              - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
              - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
              - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
              - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
              - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
              - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
              - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
              - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
              - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
              - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
              - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
              - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
              - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-PLANOGRAM
              - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
              - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
              - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
              - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
              - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
              - gs1:ReferencedFileTypeCode-QR_CODE
              - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
              - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
              - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
              - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
              - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
              - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
              - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
              - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
              - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
              - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
              - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
              - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
              - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
              - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
              - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
              - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
              - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
              - gs1:ReferencedFileTypeCode-VIDEO
              - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
              - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
              - gs1:ReferencedFileTypeCode-WEBSITE
              - gs1:ReferencedFileTypeCode-ZOOM_VIEW
              description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: A code indicating the purpose or role of file (not a MIME type) that is being referenced, for example PRODUCT_LABEL_IMAGE. This code is used when the purpose of a file is not specified in the property.
        referencedFileURL:
          type: string
          format: uri
          description: Simple text string that refers to a resource on the internet, URLs may refer to documents, resources, people, etc.
      - type: array
        items:
          type: object
          description: GS1 ReferencedFileDetails.
          properties:
            fileLanguageCode:
              type: string
              description: The specified language to which the digital asset is targeted. It is recommended to use the ISO 639-1 language code.
            filePixelHeight:
              type: integer
              description: The number of pixels along the vertical axis of the image.
            filePixelWidth:
              type: integer
              description: The number of pixels along the horizontal axis of the image.
            referencedFileEffectiveEndDateTime:
              type: string
              format: date-time
              description: The date upon which the target of this external link ceases to be effective for use.
            referencedFileEffectiveStartDateTime:
              type: string
              format: date-time
              description: The date upon which the target of this external link begins to be effective for use.
            referencedFileSize:
              anyOf:
              - type: object
                description: GS1 QuantitativeValue.
                properties:
                  unitCode:
                    type: string
                    description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                  value:
                    type: number
                    description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              - type: array
                items:
                  type: object
                  description: GS1 QuantitativeValue.
                  properties:
                    unitCode:
                      type: string
                      description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                    value:
                      type: number
                      description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              description: The size of the file as it is stored in an uncompressed format.
            referencedFileType:
              anyOf:
              - type: string
                enum:
                - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
                - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
                - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
                - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-AUDIO
                - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
                - gs1:ReferencedFileTypeCode-BARCODE
                - gs1:ReferencedFileTypeCode-CERTIFICATION
                - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
                - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
                - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
                - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
                - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
                - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
                - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
                - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
                - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
                - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-DOCUMENT
                - gs1:ReferencedFileTypeCode-DOP_SHEET
                - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
                - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
                - gs1:ReferencedFileTypeCode-ENERGY_LABEL
                - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
                - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
                - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
                - gs1:ReferencedFileTypeCode-IFU
                - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
                - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
                - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
                - gs1:ReferencedFileTypeCode-LOGO
                - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
                - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
                - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
                - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
                - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
                - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
                - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
                - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
                - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
                - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
                - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
                - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
                - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
                - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-PLANOGRAM
                - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
                - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
                - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
                - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
                - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
                - gs1:ReferencedFileTypeCode-QR_CODE
                - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
                - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
                - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
                - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
                - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
                - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
                - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
                - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
                - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
                - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
                - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
                - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
                - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
                - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
                - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
                - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
                - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
                - gs1:ReferencedFileTypeCode-VIDEO
                - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
                - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
                - gs1:ReferencedFileTypeCode-WEBSITE
                - gs1:ReferencedFileTypeCode-ZOOM_VIEW
                description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
                  - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
                  - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
                  - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-AUDIO
                  - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-BARCODE
                  - gs1:ReferencedFileTypeCode-CERTIFICATION
                  - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
                  - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
                  - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
                  - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
                  - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
                  - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
                  - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
                  - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
                  - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-DOCUMENT
                  - gs1:ReferencedFileTypeCode-DOP_SHEET
                  - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
                  - gs1:ReferencedFileTypeCode-ENERGY_LABEL
                  - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
                  - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
                  - gs1:ReferencedFileTypeCode-IFU
                  - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
                  - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
                  - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-LOGO
                  - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
                  - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
                  - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
                  - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
                  - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
                  - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
                  - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
                  - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
                  - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
                  - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
                  - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
                  - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-PLANOGRAM
                  - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
                  - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
                  - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
                  - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
                  - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
                  - gs1:ReferencedFileTypeCode-QR_CODE
                  - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
                  - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
                  - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
                  - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
                  - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
                  - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
                  - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
                  - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
                  - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
                  - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
                  - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
                  - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
                  - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
                  - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
                  - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
                  - gs1:ReferencedFileTypeCode-VIDEO
                  - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
                  - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
                  - gs1:ReferencedFileTypeCode-WEBSITE
                  - gs1:ReferencedFileTypeCode-ZOOM_VIEW
                  description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: A code indicating the purpose or role of file (not a MIME type) that is being referenced, for example PRODUCT_LABEL_IMAGE. This code is used when the purpose of a file is not specified in the property.
            referencedFileURL:
              type: string
              format: uri
              description: Simple text string that refers to a resource on the internet, URLs may refer to documents, resources, people, etc.
      description: Link to a file containing an audio clip which is relevant to the product. Examples are commercials, or instructional/ how to use audio files.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/audioFile
    authenticity:
      anyOf:
      - authenticitySecurityFeatureInstructions:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: Provides human-readable instructions about how to locate a physical security marking and read a value from it.
        authenticitySecurityFeatureInstructionsURL:
          type: string
          format: uri
          description: Links to online instructions about how to locate a physical security marking and read a value from it.
        authenticitySecurityFeatureRegularExpression:
          type: string
          description: Links to a regular expression to be used to perform syntax validation (plausibility checking) of a string value read from a physical security marking.
        authenticitySecurityFeatureType:
          anyOf:
          - type: string
            enum:
            - gs1:SecurityMarking-HOLOGRAM
            - gs1:SecurityMarking-MICROPRINTING
            - gs1:SecurityMarking-UVINK
            - gs1:SecurityMarking-WATERMARK
            description: 'GS1 code list SecurityMarking: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:SecurityMarking-HOLOGRAM
              - gs1:SecurityMarking-MICROPRINTING
              - gs1:SecurityMarking-UVINK
              - gs1:SecurityMarking-WATERMARK
              description: 'GS1 code list SecurityMarking: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: Links to a URI code value indicating a particular type of physical security marking.
        authenticitySecurityFeatureValue:
          type: string
          description: Links to a string value read from a physical security marking.
      - type: array
        items:
          type: object
          description: GS1 AuthenticityDetails.
          properties:
            authenticitySecurityFeatureInstructions:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: Provides human-readable instructions about how to locate a physical security marking and read a value from it.
            authenticitySecurityFeatureInstructionsURL:
              type: string
              format: uri
              description: Links to online instructions about how to locate a physical security marking and read a value from it.
            authenticitySecurityFeatureRegularExpression:
              type: string
              description: Links to a regular expression to be used to perform syntax validation (plausibility checking) of a string value read from a physical security marking.
            authenticitySecurityFeatureType:
              anyOf:
              - type: string
                enum:
                - gs1:SecurityMarking-HOLOGRAM
                - gs1:SecurityMarking-MICROPRINTING
                - gs1:SecurityMarking-UVINK
                - gs1:SecurityMarking-WATERMARK
                description: 'GS1 code list SecurityMarking: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:SecurityMarking-HOLOGRAM
                  - gs1:SecurityMarking-MICROPRINTING
                  - gs1:SecurityMarking-UVINK
                  - gs1:SecurityMarking-WATERMARK
                  description: 'GS1 code list SecurityMarking: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: Links to a URI code value indicating a particular type of physical security marking.
            authenticitySecurityFeatureValue:
              type: string
              description: Links to a string value read from a physical security marking.
      description: Links to details of covert/overt security markings that may be used to check authenticity of a product instance.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/authenticity
    awardPrize:
      anyOf:
      - awardPrizeCode:
          type: string
          description: Indicates the achievement of the product in relation to a prize or award, e.g. winner, runner-up, shortlisted.
        awardPrizeCountryCode:
          anyOf:
          - type: object
            description: GS1 Country.
            properties:
              countryCode:
                type: string
                description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
              countrySubdivisionCode:
                type: string
                description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
          - type: array
            items:
              type: object
              description: GS1 Country.
              properties:
                countryCode:
                  type: string
                  description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
                countrySubdivisionCode:
                  type: string
                  description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
          description: An ISO standard code identifying the country in which a prize or award is given. It is recommended to populate this property with an ISO 3166-1 country code.
        awardPrizeDescription:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: Text that describes the awards won.
        awardPrizeJury:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: Free text listing members of the jury that awarded the prize.
        awardPrizeName:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: The name of a prize or award which the product has received.
        awardPrizeYear:
          type: string
          pattern: ^[0-9]{4}$
          description: The year in which a prize or award was given.
      - type: array
        items:
          type: object
          description: GS1 AwardPrizeDetails.
          properties:
            awardPrizeCode:
              type: string
              description: Indicates the achievement of the product in relation to a prize or award, e.g. winner, runner-up, shortlisted.
            awardPrizeCountryCode:
              anyOf:
              - type: object
                description: GS1 Country.
                properties:
                  countryCode:
                    type: string
                    description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
                  countrySubdivisionCode:
                    type: string
                    description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
              - type: array
                items:
                  type: object
                  description: GS1 Country.
                  properties:
                    countryCode:
                      type: string
                      description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
                    countrySubdivisionCode:
                      type: string
                      description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
              description: An ISO standard code identifying the country in which a prize or award is given. It is recommended to populate this property with an ISO 3166-1 country code.
            awardPrizeDescription:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: Text that describes the awards won.
            awardPrizeJury:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: Free text listing members of the jury that awarded the prize.
            awardPrizeName:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: The name of a prize or award which the product has received.
            awardPrizeYear:
              type: string
              pattern: ^[0-9]{4}$
              description: The year in which a prize or award was given.
      description: An award or prize given to the product.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/awardPrize
    bestBeforeDate:
      type: string
      format: date
      description: Best before date on the label or package signifies the end of the period under which the product will retain specific quality attributes or claims even though the product may continue to retain positive quality attributes after this date. Best before date is primarily used for consumer information and may be a regulatory requirement.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/bestBeforeDate
    biotinPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Biotin Acid per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/biotinPerNutrientBasis
    brand:
      anyOf:
      - brandName:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: The brand name of the product that appears on the consumer package.
        subBrandName:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: Second level of brand. Can be a trademark. It is the primary differentiating factor that a brand owner wants to communicate to the consumer or buyer. E.g. Yummy-Cola Classic. In this example Yummy-Cola is the brand and Classic is the sub-brand.
      - type: array
        items:
          type: object
          description: GS1 Brand.
          properties:
            brandName:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: The brand name of the product that appears on the consumer package.
            subBrandName:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: Second level of brand. Can be a trademark. It is the primary differentiating factor that a brand owner wants to communicate to the consumer or buyer. E.g. Yummy-Cola Classic. In this example Yummy-Cola is the brand and Classic is the sub-brand.
      description: The brand of the product that appears on the consumer package.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/brand
    brandOwner:
      anyOf:
      - type: string
        format: uri
      - type: array
        items:
          type: string
          format: uri
      description: The brand owner of the product. The organization that is responsible for allocating the GTIN to the product. Points to Organization entities.
      x-ngsi:
        type: Relationship
        model: https://ref.gs1.org/voc/brandOwner
    calciumPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Calcium per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/calciumPerNutrientBasis
    carbohydratesPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Carbohydrates per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/carbohydratesPerNutrientBasis
    chloridePerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Chloride per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/chloridePerNutrientBasis
    cholesterolPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Cholesterol per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/cholesterolPerNutrientBasis
    chromiumPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Chromium per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/chromiumPerNutrientBasis
    colourCode:
      anyOf:
      - colourCodeList:
          type: string
          enum:
          - gs1:ColourCodeList-BUYER
          - gs1:ColourCodeList-IFPS
          - gs1:ColourCodeList-NCS
          - gs1:ColourCodeList-NRF
          - gs1:ColourCodeList-PANTONE_HEXACHROME
          - gs1:ColourCodeList-PANTONE_MATCHING
          - gs1:ColourCodeList-PANTONE_PROCESS_COLOUR
          - gs1:ColourCodeList-PANTONE_TEXTILE
          - gs1:ColourCodeList-RAL
          - gs1:ColourCodeList-SELLER
          - gs1:ColourCodeList-WWS
          description: The parties controlling the colour code lists. Dependent on colour code value.
        colourCodeValue:
          type: string
          description: A code indicating the colour of an object according to a specific code list. The applied code list is specified as additional information together with the colour code.
      - type: array
        items:
          type: object
          description: GS1 ColourCodeDetails.
          properties:
            colourCodeList:
              type: string
              enum:
              - gs1:ColourCodeList-BUYER
              - gs1:ColourCodeList-IFPS
              - gs1:ColourCodeList-NCS
              - gs1:ColourCodeList-NRF
              - gs1:ColourCodeList-PANTONE_HEXACHROME
              - gs1:ColourCodeList-PANTONE_MATCHING
              - gs1:ColourCodeList-PANTONE_PROCESS_COLOUR
              - gs1:ColourCodeList-PANTONE_TEXTILE
              - gs1:ColourCodeList-RAL
              - gs1:ColourCodeList-SELLER
              - gs1:ColourCodeList-WWS
              description: The parties controlling the colour code lists. Dependent on colour code value.
            colourCodeValue:
              type: string
              description: A code indicating the colour of an object according to a specific code list. The applied code list is specified as additional information together with the colour code.
      description: Relates to a set of details about the colour code for a product
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/colourCode
    colourDescription:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: A description of the colour of an object.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/colourDescription
    compulsoryAdditionalInformation:
      anyOf:
      - compulsoryAdditionalLabelInformation:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: The legally required/compulsory additional label information as stated on the product packaging or label.
        compulsoryAdditionalLabelInformationType:
          anyOf:
          - type: string
            enum:
            - gs1:CompulsoryAdditionalLabelInformationTypeCode-CAFFEINE
            - gs1:CompulsoryAdditionalLabelInformationTypeCode-MEAT_POULTRY_WATER_RETENTION
            - gs1:CompulsoryAdditionalLabelInformationTypeCode-PREBIOTIC
            - gs1:CompulsoryAdditionalLabelInformationTypeCode-PROBIOTICS
            - gs1:CompulsoryAdditionalLabelInformationTypeCode-SUPPLEMENTED_FOODS_CAUTION
            - gs1:CompulsoryAdditionalLabelInformationTypeCode-SWEETENERS
            description: 'GS1 code list CompulsoryAdditionalLabelInformationTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:CompulsoryAdditionalLabelInformationTypeCode-CAFFEINE
              - gs1:CompulsoryAdditionalLabelInformationTypeCode-MEAT_POULTRY_WATER_RETENTION
              - gs1:CompulsoryAdditionalLabelInformationTypeCode-PREBIOTIC
              - gs1:CompulsoryAdditionalLabelInformationTypeCode-PROBIOTICS
              - gs1:CompulsoryAdditionalLabelInformationTypeCode-SUPPLEMENTED_FOODS_CAUTION
              - gs1:CompulsoryAdditionalLabelInformationTypeCode-SWEETENERS
              description: 'GS1 code list CompulsoryAdditionalLabelInformationTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: The code indicating the type of the legally required/compulsory additional information that is stated on the product packaging label.
      - type: array
        items:
          type: object
          description: GS1 CompulsoryAdditionalInformation.
          properties:
            compulsoryAdditionalLabelInformation:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: The legally required/compulsory additional label information as stated on the product packaging or label.
            compulsoryAdditionalLabelInformationType:
              anyOf:
              - type: string
                enum:
                - gs1:CompulsoryAdditionalLabelInformationTypeCode-CAFFEINE
                - gs1:CompulsoryAdditionalLabelInformationTypeCode-MEAT_POULTRY_WATER_RETENTION
                - gs1:CompulsoryAdditionalLabelInformationTypeCode-PREBIOTIC
                - gs1:CompulsoryAdditionalLabelInformationTypeCode-PROBIOTICS
                - gs1:CompulsoryAdditionalLabelInformationTypeCode-SUPPLEMENTED_FOODS_CAUTION
                - gs1:CompulsoryAdditionalLabelInformationTypeCode-SWEETENERS
                description: 'GS1 code list CompulsoryAdditionalLabelInformationTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:CompulsoryAdditionalLabelInformationTypeCode-CAFFEINE
                  - gs1:CompulsoryAdditionalLabelInformationTypeCode-MEAT_POULTRY_WATER_RETENTION
                  - gs1:CompulsoryAdditionalLabelInformationTypeCode-PREBIOTIC
                  - gs1:CompulsoryAdditionalLabelInformationTypeCode-PROBIOTICS
                  - gs1:CompulsoryAdditionalLabelInformationTypeCode-SUPPLEMENTED_FOODS_CAUTION
                  - gs1:CompulsoryAdditionalLabelInformationTypeCode-SWEETENERS
                  description: 'GS1 code list CompulsoryAdditionalLabelInformationTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: The code indicating the type of the legally required/compulsory additional information that is stated on the product packaging label.
      description: The legally required/compulsory additional label information as stated on the product packaging or label.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/compulsoryAdditionalInformation
    consumerHandlingStorage:
      anyOf:
      - fileLanguageCode:
          type: string
          description: The specified language to which the digital asset is targeted. It is recommended to use the ISO 639-1 language code.
        filePixelHeight:
          type: integer
          description: The number of pixels along the vertical axis of the image.
        filePixelWidth:
          type: integer
          description: The number of pixels along the horizontal axis of the image.
        referencedFileEffectiveEndDateTime:
          type: string
          format: date-time
          description: The date upon which the target of this external link ceases to be effective for use.
        referencedFileEffectiveStartDateTime:
          type: string
          format: date-time
          description: The date upon which the target of this external link begins to be effective for use.
        referencedFileSize:
          anyOf:
          - type: object
            description: GS1 QuantitativeValue.
            properties:
              unitCode:
                type: string
                description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
              value:
                type: number
                description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          - type: array
            items:
              type: object
              description: GS1 QuantitativeValue.
              properties:
                unitCode:
                  type: string
                  description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                value:
                  type: number
                  description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          description: The size of the file as it is stored in an uncompressed format.
        referencedFileType:
          anyOf:
          - type: string
            enum:
            - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
            - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
            - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
            - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-AUDIO
            - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
            - gs1:ReferencedFileTypeCode-BARCODE
            - gs1:ReferencedFileTypeCode-CERTIFICATION
            - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
            - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
            - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
            - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
            - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
            - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
            - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
            - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
            - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
            - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-DOCUMENT
            - gs1:ReferencedFileTypeCode-DOP_SHEET
            - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
            - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
            - gs1:ReferencedFileTypeCode-ENERGY_LABEL
            - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
            - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
            - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
            - gs1:ReferencedFileTypeCode-IFU
            - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
            - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
            - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
            - gs1:ReferencedFileTypeCode-LOGO
            - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
            - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
            - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
            - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
            - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
            - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
            - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
            - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
            - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
            - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
            - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
            - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
            - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
            - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-PLANOGRAM
            - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
            - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
            - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
            - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
            - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
            - gs1:ReferencedFileTypeCode-QR_CODE
            - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
            - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
            - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
            - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
            - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
            - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
            - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
            - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
            - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
            - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
            - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
            - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
            - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
            - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
            - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
            - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
            - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
            - gs1:ReferencedFileTypeCode-VIDEO
            - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
            - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
            - gs1:ReferencedFileTypeCode-WEBSITE
            - gs1:ReferencedFileTypeCode-ZOOM_VIEW
            description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
              - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
              - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
              - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-AUDIO
              - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
              - gs1:ReferencedFileTypeCode-BARCODE
              - gs1:ReferencedFileTypeCode-CERTIFICATION
              - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
              - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
              - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
              - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
              - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
              - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
              - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
              - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
              - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
              - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-DOCUMENT
              - gs1:ReferencedFileTypeCode-DOP_SHEET
              - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
              - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
              - gs1:ReferencedFileTypeCode-ENERGY_LABEL
              - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
              - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
              - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
              - gs1:ReferencedFileTypeCode-IFU
              - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
              - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
              - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
              - gs1:ReferencedFileTypeCode-LOGO
              - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
              - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
              - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
              - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
              - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
              - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
              - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
              - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
              - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
              - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
              - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
              - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
              - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
              - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-PLANOGRAM
              - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
              - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
              - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
              - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
              - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
              - gs1:ReferencedFileTypeCode-QR_CODE
              - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
              - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
              - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
              - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
              - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
              - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
              - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
              - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
              - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
              - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
              - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
              - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
              - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
              - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
              - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
              - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
              - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
              - gs1:ReferencedFileTypeCode-VIDEO
              - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
              - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
              - gs1:ReferencedFileTypeCode-WEBSITE
              - gs1:ReferencedFileTypeCode-ZOOM_VIEW
              description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: A code indicating the purpose or role of file (not a MIME type) that is being referenced, for example PRODUCT_LABEL_IMAGE. This code is used when the purpose of a file is not specified in the property.
        referencedFileURL:
          type: string
          format: uri
          description: Simple text string that refers to a resource on the internet, URLs may refer to documents, resources, people, etc.
      - type: array
        items:
          type: object
          description: GS1 ReferencedFileDetails.
          properties:
            fileLanguageCode:
              type: string
              description: The specified language to which the digital asset is targeted. It is recommended to use the ISO 639-1 language code.
            filePixelHeight:
              type: integer
              description: The number of pixels along the vertical axis of the image.
            filePixelWidth:
              type: integer
              description: The number of pixels along the horizontal axis of the image.
            referencedFileEffectiveEndDateTime:
              type: string
              format: date-time
              description: The date upon which the target of this external link ceases to be effective for use.
            referencedFileEffectiveStartDateTime:
              type: string
              format: date-time
              description: The date upon which the target of this external link begins to be effective for use.
            referencedFileSize:
              anyOf:
              - type: object
                description: GS1 QuantitativeValue.
                properties:
                  unitCode:
                    type: string
                    description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                  value:
                    type: number
                    description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              - type: array
                items:
                  type: object
                  description: GS1 QuantitativeValue.
                  properties:
                    unitCode:
                      type: string
                      description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                    value:
                      type: number
                      description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              description: The size of the file as it is stored in an uncompressed format.
            referencedFileType:
              anyOf:
              - type: string
                enum:
                - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
                - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
                - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
                - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-AUDIO
                - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
                - gs1:ReferencedFileTypeCode-BARCODE
                - gs1:ReferencedFileTypeCode-CERTIFICATION
                - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
                - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
                - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
                - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
                - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
                - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
                - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
                - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
                - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
                - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-DOCUMENT
                - gs1:ReferencedFileTypeCode-DOP_SHEET
                - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
                - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
                - gs1:ReferencedFileTypeCode-ENERGY_LABEL
                - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
                - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
                - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
                - gs1:ReferencedFileTypeCode-IFU
                - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
                - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
                - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
                - gs1:ReferencedFileTypeCode-LOGO
                - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
                - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
                - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
                - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
                - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
                - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
                - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
                - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
                - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
                - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
                - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
                - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
                - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
                - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-PLANOGRAM
                - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
                - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
                - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
                - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
                - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
                - gs1:ReferencedFileTypeCode-QR_CODE
                - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
                - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
                - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
                - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
                - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
                - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
                - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
                - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
                - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
                - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
                - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
                - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
                - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
                - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
                - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
                - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
                - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
                - gs1:ReferencedFileTypeCode-VIDEO
                - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
                - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
                - gs1:ReferencedFileTypeCode-WEBSITE
                - gs1:ReferencedFileTypeCode-ZOOM_VIEW
                description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
                  - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
                  - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
                  - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-AUDIO
                  - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-BARCODE
                  - gs1:ReferencedFileTypeCode-CERTIFICATION
                  - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
                  - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
                  - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
                  - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
                  - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
                  - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
                  - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
                  - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
                  - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-DOCUMENT
                  - gs1:ReferencedFileTypeCode-DOP_SHEET
                  - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
                  - gs1:ReferencedFileTypeCode-ENERGY_LABEL
                  - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
                  - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
                  - gs1:ReferencedFileTypeCode-IFU
                  - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
                  - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
                  - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-LOGO
                  - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
                  - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
                  - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
                  - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
                  - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
                  - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
                  - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
                  - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
                  - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
                  - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
                  - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
                  - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-PLANOGRAM
                  - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
                  - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
                  - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
                  - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
                  - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
                  - gs1:ReferencedFileTypeCode-QR_CODE
                  - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
                  - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
                  - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
                  - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
                  - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
                  - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
                  - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
                  - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
                  - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
                  - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
                  - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
                  - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
                  - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
                  - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
                  - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
                  - gs1:ReferencedFileTypeCode-VIDEO
                  - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
                  - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
                  - gs1:ReferencedFileTypeCode-WEBSITE
                  - gs1:ReferencedFileTypeCode-ZOOM_VIEW
                  description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: A code indicating the purpose or role of file (not a MIME type) that is being referenced, for example PRODUCT_LABEL_IMAGE. This code is used when the purpose of a file is not specified in the property.
            referencedFileURL:
              type: string
              format: uri
              description: Simple text string that refers to a resource on the internet, URLs may refer to documents, resources, people, etc.
      description: Link to a website, file, or image containing the manufacturer's recommendations for how the consumer or end user should store and handle the product.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/consumerHandlingStorage
    consumerPackageDisclaimer:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Additional information that should be used in advertising and in displaying.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/consumerPackageDisclaimer
    consumerProductVariant:
      type: string
      description: The consumer product variant may be used to distinguish one variant of a retail consumer trade item from another if the change does not require the allocation of a different Global Trade Item Number (per the GTIN Management Standard), but communication between trading partners is required to support consumers. The brand owner is responsible for assigning the consumer product variant.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/consumerProductVariant
    consumerRecyclingInstructions:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Expresses in text the consumer recycling instructions which are normally held on the label or accompanying the product. Instructions may refer to the 'how' the consumer is supposed to sort the product and packaging materials for recycling.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/consumerRecyclingInstructions
    consumerSafetyInformation:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Information on consumer safety regarding the product.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/consumerSafetyInformation
    consumerSalesCondition:
      anyOf:
      - type: string
        enum:
        - gs1:ConsumerSalesConditionsCode-BTC
        - gs1:ConsumerSalesConditionsCode-OTC
        - gs1:ConsumerSalesConditionsCode-PRESCRIPTION_REQUIRED
        - gs1:ConsumerSalesConditionsCode-RESTRICTED_TO_SELL_16
        - gs1:ConsumerSalesConditionsCode-RESTRICTED_TO_SELL_18
        - gs1:ConsumerSalesConditionsCode-RESTRICTED_TO_SELL_21
        description: 'GS1 code list ConsumerSalesConditionsCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:ConsumerSalesConditionsCode-BTC
          - gs1:ConsumerSalesConditionsCode-OTC
          - gs1:ConsumerSalesConditionsCode-PRESCRIPTION_REQUIRED
          - gs1:ConsumerSalesConditionsCode-RESTRICTED_TO_SELL_16
          - gs1:ConsumerSalesConditionsCode-RESTRICTED_TO_SELL_18
          - gs1:ConsumerSalesConditionsCode-RESTRICTED_TO_SELL_21
          description: 'GS1 code list ConsumerSalesConditionsCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: A code indicating restrictions imposed on the product regarding how it can be sold to the consumer for example Prescription Required. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/consumerSalesCondition
    consumerStorageInstructions:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Expresses in text the consumer storage instructions of a product which are normally held on the label or accompanying the product. This information may or may not be labelled on the pack.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/consumerStorageInstructions
    consumerUsageInstructions:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Free text containing the usage instructions of a product, which are normally held on the label or accompanying the product. This information may or may not be labelled on the pack.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/consumerUsageInstructions
    copperPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Copper per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/copperPerNutrientBasis
    countryOfAssembly:
      anyOf:
      - countryCode:
          type: string
          description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
        countrySubdivisionCode:
          type: string
          description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
      - type: array
        items:
          type: object
          description: GS1 Country.
          properties:
            countryCode:
              type: string
              description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
            countrySubdivisionCode:
              type: string
              description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
      description: The place where product is assembled.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/countryOfAssembly
    countryOfLastProcessing:
      anyOf:
      - countryCode:
          type: string
          description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
        countrySubdivisionCode:
          type: string
          description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
      - type: array
        items:
          type: object
          description: GS1 Country.
          properties:
            countryCode:
              type: string
              description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
            countrySubdivisionCode:
              type: string
              description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
      description: The place where the product or ingredient was last processed and tested before importation.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/countryOfLastProcessing
    countryOfOrigin:
      anyOf:
      - countryCode:
          type: string
          description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
        countrySubdivisionCode:
          type: string
          description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
      - type: array
        items:
          type: object
          description: GS1 Country.
          properties:
            countryCode:
              type: string
              description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
            countrySubdivisionCode:
              type: string
              description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
      description: Code indicating the country of origin of the product.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/countryOfOrigin
    countryOfOriginStatement:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: A description of the geographic area the item may have originated from or has been processed.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/countryOfOriginStatement
    customerSupportCentre:
      anyOf:
      - type: string
        format: uri
      - type: array
        items:
          type: string
          format: uri
      description: The organization which provides product support to the trading partner organization to which merchandise is sold. Points to Organization entities.
      x-ngsi:
        type: Relationship
        model: https://ref.gs1.org/voc/customerSupportCentre
    dependentProprietaryProduct:
      anyOf:
      - type: string
        format: uri
      - type: array
        items:
          type: string
          format: uri
      description: Dependent products are products which are required to make the current product functional. Points to Product entities.
      x-ngsi:
        type: Relationship
        model: https://ref.gs1.org/voc/dependentProprietaryProduct
    descriptiveSize:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: An alphanumeric size factor the brand owner wishes to communicate to the consumer. IE Jumbo, Capri, Full Length, Maxi.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/descriptiveSize
    dietCode:
      anyOf:
      - dietType:
          anyOf:
          - type: string
            enum:
            - gs1:DietTypeCode-COELIAC
            - gs1:DietTypeCode-DIETETIC
            - gs1:DietTypeCode-FREE_FROM_GLUTEN
            - gs1:DietTypeCode-HALAL
            - gs1:DietTypeCode-KOSHER
            - gs1:DietTypeCode-ORGANIC
            - gs1:DietTypeCode-VEGAN
            - gs1:DietTypeCode-VEGETARIAN
            - gs1:DietTypeCode-WITHOUT_BEEF
            - gs1:DietTypeCode-WITHOUT_PORK
            description: 'GS1 code list DietTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:DietTypeCode-COELIAC
              - gs1:DietTypeCode-DIETETIC
              - gs1:DietTypeCode-FREE_FROM_GLUTEN
              - gs1:DietTypeCode-HALAL
              - gs1:DietTypeCode-KOSHER
              - gs1:DietTypeCode-ORGANIC
              - gs1:DietTypeCode-VEGAN
              - gs1:DietTypeCode-VEGETARIAN
              - gs1:DietTypeCode-WITHOUT_BEEF
              - gs1:DietTypeCode-WITHOUT_PORK
              description: 'GS1 code list DietTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: Code indicating the diet the product is suitable for example Kosher.
        dietTypeSubcode:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: Indicates a set of agreements or a certificate name that guarantees the product is permitted in a particular diet. A diet type subcode is a subclassification of a specific diet type. For example, Pareve is a diet type subcode of Kosher.
      - type: array
        items:
          type: object
          description: GS1 DietTypeCodeDetails.
          properties:
            dietType:
              anyOf:
              - type: string
                enum:
                - gs1:DietTypeCode-COELIAC
                - gs1:DietTypeCode-DIETETIC
                - gs1:DietTypeCode-FREE_FROM_GLUTEN
                - gs1:DietTypeCode-HALAL
                - gs1:DietTypeCode-KOSHER
                - gs1:DietTypeCode-ORGANIC
                - gs1:DietTypeCode-VEGAN
                - gs1:DietTypeCode-VEGETARIAN
                - gs1:DietTypeCode-WITHOUT_BEEF
                - gs1:DietTypeCode-WITHOUT_PORK
                description: 'GS1 code list DietTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:DietTypeCode-COELIAC
                  - gs1:DietTypeCode-DIETETIC
                  - gs1:DietTypeCode-FREE_FROM_GLUTEN
                  - gs1:DietTypeCode-HALAL
                  - gs1:DietTypeCode-KOSHER
                  - gs1:DietTypeCode-ORGANIC
                  - gs1:DietTypeCode-VEGAN
                  - gs1:DietTypeCode-VEGETARIAN
                  - gs1:DietTypeCode-WITHOUT_BEEF
                  - gs1:DietTypeCode-WITHOUT_PORK
                  description: 'GS1 code list DietTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: Code indicating the diet the product is suitable for example Kosher.
            dietTypeSubcode:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: Indicates a set of agreements or a certificate name that guarantees the product is permitted in a particular diet. A diet type subcode is a subclassification of a specific diet type. For example, Pareve is a diet type subcode of Kosher.
      description: Links to multiple pairs of gs1:DietTypeCode and diet type sub code (free-form text string).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/dietCode
    dietTypeDescription:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Free text for indication of diet not stated in the list of diets.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/dietTypeDescription
    drainedWeight:
      type: object
      description: The weight of the product when drained of its liquid. For example 225 GRM, Jar of pickles in vinegar.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/drainedWeight
      properties:
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
    dueDate:
      type: string
      format: date
      description: The date by which an invoice should be paid. This data element represents an attribute of a payment slip reference number, AI (8020), and a Global Location Number (GLN) of the invoicing party.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/dueDate
    energyFromFatPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Energy from Fat per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/energyFromFatPerNutrientBasis
    energyPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Energy Per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/energyPerNutrientBasis
    equivalentProduct:
      anyOf:
      - type: string
        format: uri
      - type: array
        items:
          type: string
          format: uri
      description: A product which can be substituted for the product based on supplier-defined functional equivalence to the product. Points to Product entities.
      x-ngsi:
        type: Relationship
        model: https://ref.gs1.org/voc/equivalentProduct
    expirationDate:
      type: string
      format: date
      description: The expiration date is the date that determines the limit of consumption or use of a product/coupon. Its meaning is determined based on the trade item context (e.g., for food, the date will indicate the possibility of a direct health risk resulting from use of the product after the date, for pharmaceutical products, it will indicate the possibility of an indirect health risk resulting from the ineffectiveness of the product after the date). It is often referred to as 'use by date' or 'maximum durability date'.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/expirationDate
    expirationDateTime:
      type: string
      format: date-time
      description: The manufacturer determines the expiration date and time, which is relevant only for short duration and for items that will not be sent on long distances and not outside of the time zone. A typical application of AI (7003) is in hospitals or public pharmacies for special, customised, products which may have a 'life duration' shorter than one single day. The life duration varies according the pharmaceutical substances used in the treatment. The precise expiration date and time is defined at the end of the manufacturing process, and can be barcoded on the product label as an attribute to the item's GTIN. Where there is no business requirement to express the expiration date to the nearest hour (or less), AI (17) Expiration date should be used.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/expirationDateTime
    fatPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Fat per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/fatPerNutrientBasis
    fibrePerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Fibre per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/fibrePerNutrientBasis
    firstFreezeDate:
      type: string
      format: date
      description: The first freeze date is applicable to products that are frozen directly after slaughtering, harvesting, catching or after initial processing of the product. Examples include fresh meat, meat products or fishery products. The first freeze date is determined by the organisation conducting the freezing.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/firstFreezeDate
    fluoridePerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Fluoride per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/fluoridePerNutrientBasis
    folicAcidPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Folic Acid per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/folicAcidPerNutrientBasis
    foodBeverageRefrigerationClaim:
      anyOf:
      - type: string
        enum:
        - gs1:FoodBeverageRefrigerationClaimCode-CAN_BE_REFRIGERATED
        - gs1:FoodBeverageRefrigerationClaimCode-MUST_BE_REFRIGERATED
        - gs1:FoodBeverageRefrigerationClaimCode-SHELF_STABLE
        - gs1:FoodBeverageRefrigerationClaimCode-UNIDENTIFIED
        description: 'GS1 code list FoodBeverageRefrigerationClaimCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:FoodBeverageRefrigerationClaimCode-CAN_BE_REFRIGERATED
          - gs1:FoodBeverageRefrigerationClaimCode-MUST_BE_REFRIGERATED
          - gs1:FoodBeverageRefrigerationClaimCode-SHELF_STABLE
          - gs1:FoodBeverageRefrigerationClaimCode-UNIDENTIFIED
          description: 'GS1 code list FoodBeverageRefrigerationClaimCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Identifies whether or not the product requires refrigeration. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/foodBeverageRefrigerationClaim
    foodBeverageTargetUse:
      anyOf:
      - type: string
        enum:
        - gs1:FoodBeverageTargetUseCode-ANY_MEAL
        - gs1:FoodBeverageTargetUseCode-BREAKFAST
        - gs1:FoodBeverageTargetUseCode-MAIN_MEAL
        - gs1:FoodBeverageTargetUseCode-PORTABLE_MEAL
        - gs1:FoodBeverageTargetUseCode-SNACK
        - gs1:FoodBeverageTargetUseCode-UNCLASSIFIED
        description: 'GS1 code list FoodBeverageTargetUseCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:FoodBeverageTargetUseCode-ANY_MEAL
          - gs1:FoodBeverageTargetUseCode-BREAKFAST
          - gs1:FoodBeverageTargetUseCode-MAIN_MEAL
          - gs1:FoodBeverageTargetUseCode-PORTABLE_MEAL
          - gs1:FoodBeverageTargetUseCode-SNACK
          - gs1:FoodBeverageTargetUseCode-UNCLASSIFIED
          description: 'GS1 code list FoodBeverageTargetUseCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: The type of meal the food or beverage product is targeted to for example Breakfast. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/foodBeverageTargetUse
    functionalName:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Describes use of the product or service by the consumer. Should help clarify the product classification associated with the GTIN.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/functionalName
    geneticallyModifiedDeclaration:
      anyOf:
      - type: string
        enum:
        - gs1:LevelOfContainmentCode-CONTAINS
        - gs1:LevelOfContainmentCode-FREE_FROM
        - gs1:LevelOfContainmentCode-MAY_CONTAIN
        description: 'GS1 code list LevelOfContainmentCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:LevelOfContainmentCode-CONTAINS
          - gs1:LevelOfContainmentCode-FREE_FROM
          - gs1:LevelOfContainmentCode-MAY_CONTAIN
          description: 'GS1 code list LevelOfContainmentCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: A statement of the presence or absence of genetically modified protein or DNA. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/geneticallyModifiedDeclaration
    gpcCategoryCode:
      type: string
      description: 8-digit code (GPC Brick Value) specifying a product category according to the GS1 Global Product Classification (GPC) standard. For more information see https://www.gs1.org/gpc
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/gpcCategoryCode
    gpcCategoryDescription:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: A description of the code specifying a product category according to the GS1 Global Product Classification (GPC) standard.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/gpcCategoryDescription
    grossArea:
      type: object
      description: The overall area of the item including packaging. This can be given using a number of different AI ranges that depend on the units in which the area is measured.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/grossArea
      properties:
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
    grossVolume:
      type: object
      description: The overall volume of the item including packaging. This can be given using a number of different AI ranges that depend on the units in which the volume is measured.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/grossVolume
      properties:
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
    grossWeight:
      type: object
      description: Used to identify the gross weight of the product. The gross weight includes all packaging materials of the product. At pallet level the productGrossWeight includes the weight of the pallet itself. For example, 200 GRM, value - total pounds, total grams, etc.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/grossWeight
      properties:
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
    growingMethod:
      anyOf:
      - type: string
        enum:
        - gs1:GrowingMethodCode-CAGE_FREE
        - gs1:GrowingMethodCode-CLONED_FOODS
        - gs1:GrowingMethodCode-CONVENTIONAL
        - gs1:GrowingMethodCode-FARM_RAISED
        - gs1:GrowingMethodCode-FIELD_GROWN
        - gs1:GrowingMethodCode-FLY_FREE
        - gs1:GrowingMethodCode-FREE_RANGE
        - gs1:GrowingMethodCode-GRASS_FED
        - gs1:GrowingMethodCode-GREENHOUSE
        - gs1:GrowingMethodCode-HUMANELY_RAISED
        - gs1:GrowingMethodCode-HYDROPONIC
        - gs1:GrowingMethodCode-INTEGRATED_PEST_MANAGEMENT
        - gs1:GrowingMethodCode-ORGANIC
        - gs1:GrowingMethodCode-SHADE_GROWN
        - gs1:GrowingMethodCode-SUSTAINABLE
        - gs1:GrowingMethodCode-WILD
        description: 'GS1 code list GrowingMethodCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:GrowingMethodCode-CAGE_FREE
          - gs1:GrowingMethodCode-CLONED_FOODS
          - gs1:GrowingMethodCode-CONVENTIONAL
          - gs1:GrowingMethodCode-FARM_RAISED
          - gs1:GrowingMethodCode-FIELD_GROWN
          - gs1:GrowingMethodCode-FLY_FREE
          - gs1:GrowingMethodCode-FREE_RANGE
          - gs1:GrowingMethodCode-GRASS_FED
          - gs1:GrowingMethodCode-GREENHOUSE
          - gs1:GrowingMethodCode-HUMANELY_RAISED
          - gs1:GrowingMethodCode-HYDROPONIC
          - gs1:GrowingMethodCode-INTEGRATED_PEST_MANAGEMENT
          - gs1:GrowingMethodCode-ORGANIC
          - gs1:GrowingMethodCode-SHADE_GROWN
          - gs1:GrowingMethodCode-SUSTAINABLE
          - gs1:GrowingMethodCode-WILD
          description: 'GS1 code list GrowingMethodCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: The process through which fresh produce is grown and cultivated. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/growingMethod
    gtin:
      type: string
      description: A Global Trade Item Number (GTIN) is the 14 digit GS1 Identification Key used to identify products. The key comprises a GS1 Company Prefix followed by an Item Reference Number and a Check Digit. See https://www.gs1.org/gtin for more details.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/gtin
    harvestDate:
      type: string
      format: date
      description: 'The harvest date. For example, the harvest date can be the date when an animal was slaughtered or killed, a fish has been harvested, or a crop was harvested. This date is determined by the organisation conducting the harvesting. Different organisations may use more specific terminology when referring to their specific needs and use terms such as: Date of catch or slaughter date.'
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/harvestDate
    harvestDateEnd:
      type: string
      format: date
      description: 'The harvest end date. For example, the harvest end date can be the date when an animal was slaughtered or killed, a fish has been harvested, or a crop was harvested. This end date is determined by the organisation conducting the harvesting. Different organisations may use more specific terminology when referring to their specific needs and use terms such as: Date of catch or slaughter date. When referring to animals the date range refers to the whole animal and all meat or fish cuts derived from this animal.'
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/harvestDateEnd
    harvestDateStart:
      type: string
      format: date
      description: 'The harvest start date. For example, the harvest start date can be the date when an animal was slaughtered or killed, a fish has been harvested, or a crop was harvested. This start date is determined by the organisation conducting the harvesting. Different organisations may use more specific terminology when referring to their specific needs and use terms such as: Date of catch or slaughter date. When referring to animals the date range refers to the whole animal and all meat or fish cuts derived from this animal.'
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/harvestDateStart
    hasAllergen:
      anyOf:
      - allergenLevelOfContainmentCode:
          anyOf:
          - type: string
            enum:
            - gs1:LevelOfContainmentCode-CONTAINS
            - gs1:LevelOfContainmentCode-FREE_FROM
            - gs1:LevelOfContainmentCode-MAY_CONTAIN
            description: 'GS1 code list LevelOfContainmentCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:LevelOfContainmentCode-CONTAINS
              - gs1:LevelOfContainmentCode-FREE_FROM
              - gs1:LevelOfContainmentCode-MAY_CONTAIN
              description: 'GS1 code list LevelOfContainmentCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: Code specifying the level of presence of the allergen.
        allergenType:
          anyOf:
          - type: string
            enum:
            - gs1:AllergenTypeCode-AA
            - gs1:AllergenTypeCode-ABD
            - gs1:AllergenTypeCode-ABE
            - gs1:AllergenTypeCode-ABF
            - gs1:AllergenTypeCode-ABG
            - gs1:AllergenTypeCode-ABH
            - gs1:AllergenTypeCode-ABI
            - gs1:AllergenTypeCode-ABJ
            - gs1:AllergenTypeCode-ABK
            - gs1:AllergenTypeCode-ABL
            - gs1:AllergenTypeCode-ABN
            - gs1:AllergenTypeCode-AC
            - gs1:AllergenTypeCode-ACP
            - gs1:AllergenTypeCode-AD
            - gs1:AllergenTypeCode-ADB
            - gs1:AllergenTypeCode-ADC
            - gs1:AllergenTypeCode-ADE
            - gs1:AllergenTypeCode-ADF
            - gs1:AllergenTypeCode-ADG
            - gs1:AllergenTypeCode-ADH
            - gs1:AllergenTypeCode-ADI
            - gs1:AllergenTypeCode-ADJ
            - gs1:AllergenTypeCode-ADK
            - gs1:AllergenTypeCode-ADL
            - gs1:AllergenTypeCode-ADM
            - gs1:AllergenTypeCode-ADP
            - gs1:AllergenTypeCode-ADQ
            - gs1:AllergenTypeCode-ADR
            - gs1:AllergenTypeCode-ADS
            - gs1:AllergenTypeCode-ADT
            - gs1:AllergenTypeCode-ADU
            - gs1:AllergenTypeCode-ADV
            - gs1:AllergenTypeCode-ADW
            - gs1:AllergenTypeCode-AE
            - gs1:AllergenTypeCode-AF
            - gs1:AllergenTypeCode-AH
            - gs1:AllergenTypeCode-AI
            - gs1:AllergenTypeCode-AJF
            - gs1:AllergenTypeCode-AL
            - gs1:AllergenTypeCode-AM
            - gs1:AllergenTypeCode-AN
            - gs1:AllergenTypeCode-ANO
            - gs1:AllergenTypeCode-AP
            - gs1:AllergenTypeCode-APL
            - gs1:AllergenTypeCode-AS
            - gs1:AllergenTypeCode-ASD
            - gs1:AllergenTypeCode-AU
            - gs1:AllergenTypeCode-AW
            - gs1:AllergenTypeCode-AWF
            - gs1:AllergenTypeCode-AY
            - gs1:AllergenTypeCode-BA
            - gs1:AllergenTypeCode-BAS
            - gs1:AllergenTypeCode-BB
            - gs1:AllergenTypeCode-BC
            - gs1:AllergenTypeCode-BE
            - gs1:AllergenTypeCode-BF
            - gs1:AllergenTypeCode-BFD
            - gs1:AllergenTypeCode-BFH
            - gs1:AllergenTypeCode-BI
            - gs1:AllergenTypeCode-BLF
            - gs1:AllergenTypeCode-BM
            - gs1:AllergenTypeCode-BN
            - gs1:AllergenTypeCode-BND
            - gs1:AllergenTypeCode-BO
            - gs1:AllergenTypeCode-BP
            - gs1:AllergenTypeCode-BQ
            - gs1:AllergenTypeCode-BR
            - gs1:AllergenTypeCode-BRC
            - gs1:AllergenTypeCode-BRM
            - gs1:AllergenTypeCode-BS
            - gs1:AllergenTypeCode-BWD
            - gs1:AllergenTypeCode-CA
            - gs1:AllergenTypeCode-CFD
            - gs1:AllergenTypeCode-CFH
            - gs1:AllergenTypeCode-CHB
            - gs1:AllergenTypeCode-CHR
            - gs1:AllergenTypeCode-CKF
            - gs1:AllergenTypeCode-CL
            - gs1:AllergenTypeCode-CLM
            - gs1:AllergenTypeCode-CM
            - gs1:AllergenTypeCode-CN
            - gs1:AllergenTypeCode-CO
            - gs1:AllergenTypeCode-COK
            - gs1:AllergenTypeCode-CON
            - gs1:AllergenTypeCode-CS
            - gs1:AllergenTypeCode-CSC
            - gs1:AllergenTypeCode-CT
            - gs1:AllergenTypeCode-DA
            - gs1:AllergenTypeCode-DMF
            - gs1:AllergenTypeCode-DP
            - gs1:AllergenTypeCode-DYF
            - gs1:AllergenTypeCode-EG
            - gs1:AllergenTypeCode-EOD
            - gs1:AllergenTypeCode-EP
            - gs1:AllergenTypeCode-EV
            - gs1:AllergenTypeCode-FA
            - gs1:AllergenTypeCode-FH
            - gs1:AllergenTypeCode-FT
            - gs1:AllergenTypeCode-GB
            - gs1:AllergenTypeCode-GE
            - gs1:AllergenTypeCode-GK
            - gs1:AllergenTypeCode-GL
            - gs1:AllergenTypeCode-GO
            - gs1:AllergenTypeCode-GOM
            - gs1:AllergenTypeCode-GS
            - gs1:AllergenTypeCode-GTD
            - gs1:AllergenTypeCode-HB
            - gs1:AllergenTypeCode-HC
            - gs1:AllergenTypeCode-HD
            - gs1:AllergenTypeCode-HE
            - gs1:AllergenTypeCode-HH
            - gs1:AllergenTypeCode-HN
            - gs1:AllergenTypeCode-HP
            - gs1:AllergenTypeCode-HX
            - gs1:AllergenTypeCode-HY
            - gs1:AllergenTypeCode-JCH
            - gs1:AllergenTypeCode-JFD
            - gs1:AllergenTypeCode-KWD
            - gs1:AllergenTypeCode-LGD
            - gs1:AllergenTypeCode-LMT
            - gs1:AllergenTypeCode-LSN
            - gs1:AllergenTypeCode-LX
            - gs1:AllergenTypeCode-MAC
            - gs1:AllergenTypeCode-MAL
            - gs1:AllergenTypeCode-MFD
            - gs1:AllergenTypeCode-MH
            - gs1:AllergenTypeCode-MKF
            - gs1:AllergenTypeCode-ML
            - gs1:AllergenTypeCode-MM
            - gs1:AllergenTypeCode-MMD
            - gs1:AllergenTypeCode-MOD
            - gs1:AllergenTypeCode-MSS
            - gs1:AllergenTypeCode-NC
            - gs1:AllergenTypeCode-NE
            - gs1:AllergenTypeCode-NK
            - gs1:AllergenTypeCode-NL
            - gs1:AllergenTypeCode-NM
            - gs1:AllergenTypeCode-NP
            - gs1:AllergenTypeCode-NR
            - gs1:AllergenTypeCode-NW
            - gs1:AllergenTypeCode-OCT
            - gs1:AllergenTypeCode-OFD
            - gs1:AllergenTypeCode-OGD
            - gs1:AllergenTypeCode-ON
            - gs1:AllergenTypeCode-ORR
            - gs1:AllergenTypeCode-OYS
            - gs1:AllergenTypeCode-PER
            - gs1:AllergenTypeCode-PFD
            - gs1:AllergenTypeCode-PGT
            - gs1:AllergenTypeCode-PHD
            - gs1:AllergenTypeCode-PLC
            - gs1:AllergenTypeCode-PM
            - gs1:AllergenTypeCode-PN
            - gs1:AllergenTypeCode-PO
            - gs1:AllergenTypeCode-POM
            - gs1:AllergenTypeCode-PP
            - gs1:AllergenTypeCode-PRG
            - gs1:AllergenTypeCode-PS
            - gs1:AllergenTypeCode-QUA
            - gs1:AllergenTypeCode-ROF
            - gs1:AllergenTypeCode-SA
            - gs1:AllergenTypeCode-SAD
            - gs1:AllergenTypeCode-SAR
            - gs1:AllergenTypeCode-SB
            - gs1:AllergenTypeCode-SC
            - gs1:AllergenTypeCode-SCA
            - gs1:AllergenTypeCode-SD
            - gs1:AllergenTypeCode-SDF
            - gs1:AllergenTypeCode-SE
            - gs1:AllergenTypeCode-SF
            - gs1:AllergenTypeCode-SFD
            - gs1:AllergenTypeCode-SFT
            - gs1:AllergenTypeCode-SG
            - gs1:AllergenTypeCode-SH
            - gs1:AllergenTypeCode-SHD
            - gs1:AllergenTypeCode-SHK
            - gs1:AllergenTypeCode-SI
            - gs1:AllergenTypeCode-SJ
            - gs1:AllergenTypeCode-SK
            - gs1:AllergenTypeCode-SL
            - gs1:AllergenTypeCode-SM
            - gs1:AllergenTypeCode-SMF
            - gs1:AllergenTypeCode-SMR
            - gs1:AllergenTypeCode-SMT
            - gs1:AllergenTypeCode-SN
            - gs1:AllergenTypeCode-SO
            - gs1:AllergenTypeCode-SP
            - gs1:AllergenTypeCode-SPF
            - gs1:AllergenTypeCode-SQU
            - gs1:AllergenTypeCode-SR
            - gs1:AllergenTypeCode-SS
            - gs1:AllergenTypeCode-ST
            - gs1:AllergenTypeCode-STG
            - gs1:AllergenTypeCode-SU
            - gs1:AllergenTypeCode-SW
            - gs1:AllergenTypeCode-SX
            - gs1:AllergenTypeCode-TA
            - gs1:AllergenTypeCode-TD
            - gs1:AllergenTypeCode-TFD
            - gs1:AllergenTypeCode-TR
            - gs1:AllergenTypeCode-TTD
            - gs1:AllergenTypeCode-TUR
            - gs1:AllergenTypeCode-UM
            - gs1:AllergenTypeCode-UN
            - gs1:AllergenTypeCode-UW
            - gs1:AllergenTypeCode-WFD
            - gs1:AllergenTypeCode-WHK
            - gs1:AllergenTypeCode-WHT
            - gs1:AllergenTypeCode-X99
            - gs1:AllergenTypeCode-YMD
            description: 'GS1 code list AllergenTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:AllergenTypeCode-AA
              - gs1:AllergenTypeCode-ABD
              - gs1:AllergenTypeCode-ABE
              - gs1:AllergenTypeCode-ABF
              - gs1:AllergenTypeCode-ABG
              - gs1:AllergenTypeCode-ABH
              - gs1:AllergenTypeCode-ABI
              - gs1:AllergenTypeCode-ABJ
              - gs1:AllergenTypeCode-ABK
              - gs1:AllergenTypeCode-ABL
              - gs1:AllergenTypeCode-ABN
              - gs1:AllergenTypeCode-AC
              - gs1:AllergenTypeCode-ACP
              - gs1:AllergenTypeCode-AD
              - gs1:AllergenTypeCode-ADB
              - gs1:AllergenTypeCode-ADC
              - gs1:AllergenTypeCode-ADE
              - gs1:AllergenTypeCode-ADF
              - gs1:AllergenTypeCode-ADG
              - gs1:AllergenTypeCode-ADH
              - gs1:AllergenTypeCode-ADI
              - gs1:AllergenTypeCode-ADJ
              - gs1:AllergenTypeCode-ADK
              - gs1:AllergenTypeCode-ADL
              - gs1:AllergenTypeCode-ADM
              - gs1:AllergenTypeCode-ADP
              - gs1:AllergenTypeCode-ADQ
              - gs1:AllergenTypeCode-ADR
              - gs1:AllergenTypeCode-ADS
              - gs1:AllergenTypeCode-ADT
              - gs1:AllergenTypeCode-ADU
              - gs1:AllergenTypeCode-ADV
              - gs1:AllergenTypeCode-ADW
              - gs1:AllergenTypeCode-AE
              - gs1:AllergenTypeCode-AF
              - gs1:AllergenTypeCode-AH
              - gs1:AllergenTypeCode-AI
              - gs1:AllergenTypeCode-AJF
              - gs1:AllergenTypeCode-AL
              - gs1:AllergenTypeCode-AM
              - gs1:AllergenTypeCode-AN
              - gs1:AllergenTypeCode-ANO
              - gs1:AllergenTypeCode-AP
              - gs1:AllergenTypeCode-APL
              - gs1:AllergenTypeCode-AS
              - gs1:AllergenTypeCode-ASD
              - gs1:AllergenTypeCode-AU
              - gs1:AllergenTypeCode-AW
              - gs1:AllergenTypeCode-AWF
              - gs1:AllergenTypeCode-AY
              - gs1:AllergenTypeCode-BA
              - gs1:AllergenTypeCode-BAS
              - gs1:AllergenTypeCode-BB
              - gs1:AllergenTypeCode-BC
              - gs1:AllergenTypeCode-BE
              - gs1:AllergenTypeCode-BF
              - gs1:AllergenTypeCode-BFD
              - gs1:AllergenTypeCode-BFH
              - gs1:AllergenTypeCode-BI
              - gs1:AllergenTypeCode-BLF
              - gs1:AllergenTypeCode-BM
              - gs1:AllergenTypeCode-BN
              - gs1:AllergenTypeCode-BND
              - gs1:AllergenTypeCode-BO
              - gs1:AllergenTypeCode-BP
              - gs1:AllergenTypeCode-BQ
              - gs1:AllergenTypeCode-BR
              - gs1:AllergenTypeCode-BRC
              - gs1:AllergenTypeCode-BRM
              - gs1:AllergenTypeCode-BS
              - gs1:AllergenTypeCode-BWD
              - gs1:AllergenTypeCode-CA
              - gs1:AllergenTypeCode-CFD
              - gs1:AllergenTypeCode-CFH
              - gs1:AllergenTypeCode-CHB
              - gs1:AllergenTypeCode-CHR
              - gs1:AllergenTypeCode-CKF
              - gs1:AllergenTypeCode-CL
              - gs1:AllergenTypeCode-CLM
              - gs1:AllergenTypeCode-CM
              - gs1:AllergenTypeCode-CN
              - gs1:AllergenTypeCode-CO
              - gs1:AllergenTypeCode-COK
              - gs1:AllergenTypeCode-CON
              - gs1:AllergenTypeCode-CS
              - gs1:AllergenTypeCode-CSC
              - gs1:AllergenTypeCode-CT
              - gs1:AllergenTypeCode-DA
              - gs1:AllergenTypeCode-DMF
              - gs1:AllergenTypeCode-DP
              - gs1:AllergenTypeCode-DYF
              - gs1:AllergenTypeCode-EG
              - gs1:AllergenTypeCode-EOD
              - gs1:AllergenTypeCode-EP
              - gs1:AllergenTypeCode-EV
              - gs1:AllergenTypeCode-FA
              - gs1:AllergenTypeCode-FH
              - gs1:AllergenTypeCode-FT
              - gs1:AllergenTypeCode-GB
              - gs1:AllergenTypeCode-GE
              - gs1:AllergenTypeCode-GK
              - gs1:AllergenTypeCode-GL
              - gs1:AllergenTypeCode-GO
              - gs1:AllergenTypeCode-GOM
              - gs1:AllergenTypeCode-GS
              - gs1:AllergenTypeCode-GTD
              - gs1:AllergenTypeCode-HB
              - gs1:AllergenTypeCode-HC
              - gs1:AllergenTypeCode-HD
              - gs1:AllergenTypeCode-HE
              - gs1:AllergenTypeCode-HH
              - gs1:AllergenTypeCode-HN
              - gs1:AllergenTypeCode-HP
              - gs1:AllergenTypeCode-HX
              - gs1:AllergenTypeCode-HY
              - gs1:AllergenTypeCode-JCH
              - gs1:AllergenTypeCode-JFD
              - gs1:AllergenTypeCode-KWD
              - gs1:AllergenTypeCode-LGD
              - gs1:AllergenTypeCode-LMT
              - gs1:AllergenTypeCode-LSN
              - gs1:AllergenTypeCode-LX
              - gs1:AllergenTypeCode-MAC
              - gs1:AllergenTypeCode-MAL
              - gs1:AllergenTypeCode-MFD
              - gs1:AllergenTypeCode-MH
              - gs1:AllergenTypeCode-MKF
              - gs1:AllergenTypeCode-ML
              - gs1:AllergenTypeCode-MM
              - gs1:AllergenTypeCode-MMD
              - gs1:AllergenTypeCode-MOD
              - gs1:AllergenTypeCode-MSS
              - gs1:AllergenTypeCode-NC
              - gs1:AllergenTypeCode-NE
              - gs1:AllergenTypeCode-NK
              - gs1:AllergenTypeCode-NL
              - gs1:AllergenTypeCode-NM
              - gs1:AllergenTypeCode-NP
              - gs1:AllergenTypeCode-NR
              - gs1:AllergenTypeCode-NW
              - gs1:AllergenTypeCode-OCT
              - gs1:AllergenTypeCode-OFD
              - gs1:AllergenTypeCode-OGD
              - gs1:AllergenTypeCode-ON
              - gs1:AllergenTypeCode-ORR
              - gs1:AllergenTypeCode-OYS
              - gs1:AllergenTypeCode-PER
              - gs1:AllergenTypeCode-PFD
              - gs1:AllergenTypeCode-PGT
              - gs1:AllergenTypeCode-PHD
              - gs1:AllergenTypeCode-PLC
              - gs1:AllergenTypeCode-PM
              - gs1:AllergenTypeCode-PN
              - gs1:AllergenTypeCode-PO
              - gs1:AllergenTypeCode-POM
              - gs1:AllergenTypeCode-PP
              - gs1:AllergenTypeCode-PRG
              - gs1:AllergenTypeCode-PS
              - gs1:AllergenTypeCode-QUA
              - gs1:AllergenTypeCode-ROF
              - gs1:AllergenTypeCode-SA
              - gs1:AllergenTypeCode-SAD
              - gs1:AllergenTypeCode-SAR
              - gs1:AllergenTypeCode-SB
              - gs1:AllergenTypeCode-SC
              - gs1:AllergenTypeCode-SCA
              - gs1:AllergenTypeCode-SD
              - gs1:AllergenTypeCode-SDF
              - gs1:AllergenTypeCode-SE
              - gs1:AllergenTypeCode-SF
              - gs1:AllergenTypeCode-SFD
              - gs1:AllergenTypeCode-SFT
              - gs1:AllergenTypeCode-SG
              - gs1:AllergenTypeCode-SH
              - gs1:AllergenTypeCode-SHD
              - gs1:AllergenTypeCode-SHK
              - gs1:AllergenTypeCode-SI
              - gs1:AllergenTypeCode-SJ
              - gs1:AllergenTypeCode-SK
              - gs1:AllergenTypeCode-SL
              - gs1:AllergenTypeCode-SM
              - gs1:AllergenTypeCode-SMF
              - gs1:AllergenTypeCode-SMR
              - gs1:AllergenTypeCode-SMT
              - gs1:AllergenTypeCode-SN
              - gs1:AllergenTypeCode-SO
              - gs1:AllergenTypeCode-SP
              - gs1:AllergenTypeCode-SPF
              - gs1:AllergenTypeCode-SQU
              - gs1:AllergenTypeCode-SR
              - gs1:AllergenTypeCode-SS
              - gs1:AllergenTypeCode-ST
              - gs1:AllergenTypeCode-STG
              - gs1:AllergenTypeCode-SU
              - gs1:AllergenTypeCode-SW
              - gs1:AllergenTypeCode-SX
              - gs1:AllergenTypeCode-TA
              - gs1:AllergenTypeCode-TD
              - gs1:AllergenTypeCode-TFD
              - gs1:AllergenTypeCode-TR
              - gs1:AllergenTypeCode-TTD
              - gs1:AllergenTypeCode-TUR
              - gs1:AllergenTypeCode-UM
              - gs1:AllergenTypeCode-UN
              - gs1:AllergenTypeCode-UW
              - gs1:AllergenTypeCode-WFD
              - gs1:AllergenTypeCode-WHK
              - gs1:AllergenTypeCode-WHT
              - gs1:AllergenTypeCode-X99
              - gs1:AllergenTypeCode-YMD
              description: 'GS1 code list AllergenTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: Code specifying the type of allergen.
      - type: array
        items:
          type: object
          description: GS1 AllergenDetails.
          properties:
            allergenLevelOfContainmentCode:
              anyOf:
              - type: string
                enum:
                - gs1:LevelOfContainmentCode-CONTAINS
                - gs1:LevelOfContainmentCode-FREE_FROM
                - gs1:LevelOfContainmentCode-MAY_CONTAIN
                description: 'GS1 code list LevelOfContainmentCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:LevelOfContainmentCode-CONTAINS
                  - gs1:LevelOfContainmentCode-FREE_FROM
                  - gs1:LevelOfContainmentCode-MAY_CONTAIN
                  description: 'GS1 code list LevelOfContainmentCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: Code specifying the level of presence of the allergen.
            allergenType:
              anyOf:
              - type: string
                enum:
                - gs1:AllergenTypeCode-AA
                - gs1:AllergenTypeCode-ABD
                - gs1:AllergenTypeCode-ABE
                - gs1:AllergenTypeCode-ABF
                - gs1:AllergenTypeCode-ABG
                - gs1:AllergenTypeCode-ABH
                - gs1:AllergenTypeCode-ABI
                - gs1:AllergenTypeCode-ABJ
                - gs1:AllergenTypeCode-ABK
                - gs1:AllergenTypeCode-ABL
                - gs1:AllergenTypeCode-ABN
                - gs1:AllergenTypeCode-AC
                - gs1:AllergenTypeCode-ACP
                - gs1:AllergenTypeCode-AD
                - gs1:AllergenTypeCode-ADB
                - gs1:AllergenTypeCode-ADC
                - gs1:AllergenTypeCode-ADE
                - gs1:AllergenTypeCode-ADF
                - gs1:AllergenTypeCode-ADG
                - gs1:AllergenTypeCode-ADH
                - gs1:AllergenTypeCode-ADI
                - gs1:AllergenTypeCode-ADJ
                - gs1:AllergenTypeCode-ADK
                - gs1:AllergenTypeCode-ADL
                - gs1:AllergenTypeCode-ADM
                - gs1:AllergenTypeCode-ADP
                - gs1:AllergenTypeCode-ADQ
                - gs1:AllergenTypeCode-ADR
                - gs1:AllergenTypeCode-ADS
                - gs1:AllergenTypeCode-ADT
                - gs1:AllergenTypeCode-ADU
                - gs1:AllergenTypeCode-ADV
                - gs1:AllergenTypeCode-ADW
                - gs1:AllergenTypeCode-AE
                - gs1:AllergenTypeCode-AF
                - gs1:AllergenTypeCode-AH
                - gs1:AllergenTypeCode-AI
                - gs1:AllergenTypeCode-AJF
                - gs1:AllergenTypeCode-AL
                - gs1:AllergenTypeCode-AM
                - gs1:AllergenTypeCode-AN
                - gs1:AllergenTypeCode-ANO
                - gs1:AllergenTypeCode-AP
                - gs1:AllergenTypeCode-APL
                - gs1:AllergenTypeCode-AS
                - gs1:AllergenTypeCode-ASD
                - gs1:AllergenTypeCode-AU
                - gs1:AllergenTypeCode-AW
                - gs1:AllergenTypeCode-AWF
                - gs1:AllergenTypeCode-AY
                - gs1:AllergenTypeCode-BA
                - gs1:AllergenTypeCode-BAS
                - gs1:AllergenTypeCode-BB
                - gs1:AllergenTypeCode-BC
                - gs1:AllergenTypeCode-BE
                - gs1:AllergenTypeCode-BF
                - gs1:AllergenTypeCode-BFD
                - gs1:AllergenTypeCode-BFH
                - gs1:AllergenTypeCode-BI
                - gs1:AllergenTypeCode-BLF
                - gs1:AllergenTypeCode-BM
                - gs1:AllergenTypeCode-BN
                - gs1:AllergenTypeCode-BND
                - gs1:AllergenTypeCode-BO
                - gs1:AllergenTypeCode-BP
                - gs1:AllergenTypeCode-BQ
                - gs1:AllergenTypeCode-BR
                - gs1:AllergenTypeCode-BRC
                - gs1:AllergenTypeCode-BRM
                - gs1:AllergenTypeCode-BS
                - gs1:AllergenTypeCode-BWD
                - gs1:AllergenTypeCode-CA
                - gs1:AllergenTypeCode-CFD
                - gs1:AllergenTypeCode-CFH
                - gs1:AllergenTypeCode-CHB
                - gs1:AllergenTypeCode-CHR
                - gs1:AllergenTypeCode-CKF
                - gs1:AllergenTypeCode-CL
                - gs1:AllergenTypeCode-CLM
                - gs1:AllergenTypeCode-CM
                - gs1:AllergenTypeCode-CN
                - gs1:AllergenTypeCode-CO
                - gs1:AllergenTypeCode-COK
                - gs1:AllergenTypeCode-CON
                - gs1:AllergenTypeCode-CS
                - gs1:AllergenTypeCode-CSC
                - gs1:AllergenTypeCode-CT
                - gs1:AllergenTypeCode-DA
                - gs1:AllergenTypeCode-DMF
                - gs1:AllergenTypeCode-DP
                - gs1:AllergenTypeCode-DYF
                - gs1:AllergenTypeCode-EG
                - gs1:AllergenTypeCode-EOD
                - gs1:AllergenTypeCode-EP
                - gs1:AllergenTypeCode-EV
                - gs1:AllergenTypeCode-FA
                - gs1:AllergenTypeCode-FH
                - gs1:AllergenTypeCode-FT
                - gs1:AllergenTypeCode-GB
                - gs1:AllergenTypeCode-GE
                - gs1:AllergenTypeCode-GK
                - gs1:AllergenTypeCode-GL
                - gs1:AllergenTypeCode-GO
                - gs1:AllergenTypeCode-GOM
                - gs1:AllergenTypeCode-GS
                - gs1:AllergenTypeCode-GTD
                - gs1:AllergenTypeCode-HB
                - gs1:AllergenTypeCode-HC
                - gs1:AllergenTypeCode-HD
                - gs1:AllergenTypeCode-HE
                - gs1:AllergenTypeCode-HH
                - gs1:AllergenTypeCode-HN
                - gs1:AllergenTypeCode-HP
                - gs1:AllergenTypeCode-HX
                - gs1:AllergenTypeCode-HY
                - gs1:AllergenTypeCode-JCH
                - gs1:AllergenTypeCode-JFD
                - gs1:AllergenTypeCode-KWD
                - gs1:AllergenTypeCode-LGD
                - gs1:AllergenTypeCode-LMT
                - gs1:AllergenTypeCode-LSN
                - gs1:AllergenTypeCode-LX
                - gs1:AllergenTypeCode-MAC
                - gs1:AllergenTypeCode-MAL
                - gs1:AllergenTypeCode-MFD
                - gs1:AllergenTypeCode-MH
                - gs1:AllergenTypeCode-MKF
                - gs1:AllergenTypeCode-ML
                - gs1:AllergenTypeCode-MM
                - gs1:AllergenTypeCode-MMD
                - gs1:AllergenTypeCode-MOD
                - gs1:AllergenTypeCode-MSS
                - gs1:AllergenTypeCode-NC
                - gs1:AllergenTypeCode-NE
                - gs1:AllergenTypeCode-NK
                - gs1:AllergenTypeCode-NL
                - gs1:AllergenTypeCode-NM
                - gs1:AllergenTypeCode-NP
                - gs1:AllergenTypeCode-NR
                - gs1:AllergenTypeCode-NW
                - gs1:AllergenTypeCode-OCT
                - gs1:AllergenTypeCode-OFD
                - gs1:AllergenTypeCode-OGD
                - gs1:AllergenTypeCode-ON
                - gs1:AllergenTypeCode-ORR
                - gs1:AllergenTypeCode-OYS
                - gs1:AllergenTypeCode-PER
                - gs1:AllergenTypeCode-PFD
                - gs1:AllergenTypeCode-PGT
                - gs1:AllergenTypeCode-PHD
                - gs1:AllergenTypeCode-PLC
                - gs1:AllergenTypeCode-PM
                - gs1:AllergenTypeCode-PN
                - gs1:AllergenTypeCode-PO
                - gs1:AllergenTypeCode-POM
                - gs1:AllergenTypeCode-PP
                - gs1:AllergenTypeCode-PRG
                - gs1:AllergenTypeCode-PS
                - gs1:AllergenTypeCode-QUA
                - gs1:AllergenTypeCode-ROF
                - gs1:AllergenTypeCode-SA
                - gs1:AllergenTypeCode-SAD
                - gs1:AllergenTypeCode-SAR
                - gs1:AllergenTypeCode-SB
                - gs1:AllergenTypeCode-SC
                - gs1:AllergenTypeCode-SCA
                - gs1:AllergenTypeCode-SD
                - gs1:AllergenTypeCode-SDF
                - gs1:AllergenTypeCode-SE
                - gs1:AllergenTypeCode-SF
                - gs1:AllergenTypeCode-SFD
                - gs1:AllergenTypeCode-SFT
                - gs1:AllergenTypeCode-SG
                - gs1:AllergenTypeCode-SH
                - gs1:AllergenTypeCode-SHD
                - gs1:AllergenTypeCode-SHK
                - gs1:AllergenTypeCode-SI
                - gs1:AllergenTypeCode-SJ
                - gs1:AllergenTypeCode-SK
                - gs1:AllergenTypeCode-SL
                - gs1:AllergenTypeCode-SM
                - gs1:AllergenTypeCode-SMF
                - gs1:AllergenTypeCode-SMR
                - gs1:AllergenTypeCode-SMT
                - gs1:AllergenTypeCode-SN
                - gs1:AllergenTypeCode-SO
                - gs1:AllergenTypeCode-SP
                - gs1:AllergenTypeCode-SPF
                - gs1:AllergenTypeCode-SQU
                - gs1:AllergenTypeCode-SR
                - gs1:AllergenTypeCode-SS
                - gs1:AllergenTypeCode-ST
                - gs1:AllergenTypeCode-STG
                - gs1:AllergenTypeCode-SU
                - gs1:AllergenTypeCode-SW
                - gs1:AllergenTypeCode-SX
                - gs1:AllergenTypeCode-TA
                - gs1:AllergenTypeCode-TD
                - gs1:AllergenTypeCode-TFD
                - gs1:AllergenTypeCode-TR
                - gs1:AllergenTypeCode-TTD
                - gs1:AllergenTypeCode-TUR
                - gs1:AllergenTypeCode-UM
                - gs1:AllergenTypeCode-UN
                - gs1:AllergenTypeCode-UW
                - gs1:AllergenTypeCode-WFD
                - gs1:AllergenTypeCode-WHK
                - gs1:AllergenTypeCode-WHT
                - gs1:AllergenTypeCode-X99
                - gs1:AllergenTypeCode-YMD
                description: 'GS1 code list AllergenTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:AllergenTypeCode-AA
                  - gs1:AllergenTypeCode-ABD
                  - gs1:AllergenTypeCode-ABE
                  - gs1:AllergenTypeCode-ABF
                  - gs1:AllergenTypeCode-ABG
                  - gs1:AllergenTypeCode-ABH
                  - gs1:AllergenTypeCode-ABI
                  - gs1:AllergenTypeCode-ABJ
                  - gs1:AllergenTypeCode-ABK
                  - gs1:AllergenTypeCode-ABL
                  - gs1:AllergenTypeCode-ABN
                  - gs1:AllergenTypeCode-AC
                  - gs1:AllergenTypeCode-ACP
                  - gs1:AllergenTypeCode-AD
                  - gs1:AllergenTypeCode-ADB
                  - gs1:AllergenTypeCode-ADC
                  - gs1:AllergenTypeCode-ADE
                  - gs1:AllergenTypeCode-ADF
                  - gs1:AllergenTypeCode-ADG
                  - gs1:AllergenTypeCode-ADH
                  - gs1:AllergenTypeCode-ADI
                  - gs1:AllergenTypeCode-ADJ
                  - gs1:AllergenTypeCode-ADK
                  - gs1:AllergenTypeCode-ADL
                  - gs1:AllergenTypeCode-ADM
                  - gs1:AllergenTypeCode-ADP
                  - gs1:AllergenTypeCode-ADQ
                  - gs1:AllergenTypeCode-ADR
                  - gs1:AllergenTypeCode-ADS
                  - gs1:AllergenTypeCode-ADT
                  - gs1:AllergenTypeCode-ADU
                  - gs1:AllergenTypeCode-ADV
                  - gs1:AllergenTypeCode-ADW
                  - gs1:AllergenTypeCode-AE
                  - gs1:AllergenTypeCode-AF
                  - gs1:AllergenTypeCode-AH
                  - gs1:AllergenTypeCode-AI
                  - gs1:AllergenTypeCode-AJF
                  - gs1:AllergenTypeCode-AL
                  - gs1:AllergenTypeCode-AM
                  - gs1:AllergenTypeCode-AN
                  - gs1:AllergenTypeCode-ANO
                  - gs1:AllergenTypeCode-AP
                  - gs1:AllergenTypeCode-APL
                  - gs1:AllergenTypeCode-AS
                  - gs1:AllergenTypeCode-ASD
                  - gs1:AllergenTypeCode-AU
                  - gs1:AllergenTypeCode-AW
                  - gs1:AllergenTypeCode-AWF
                  - gs1:AllergenTypeCode-AY
                  - gs1:AllergenTypeCode-BA
                  - gs1:AllergenTypeCode-BAS
                  - gs1:AllergenTypeCode-BB
                  - gs1:AllergenTypeCode-BC
                  - gs1:AllergenTypeCode-BE
                  - gs1:AllergenTypeCode-BF
                  - gs1:AllergenTypeCode-BFD
                  - gs1:AllergenTypeCode-BFH
                  - gs1:AllergenTypeCode-BI
                  - gs1:AllergenTypeCode-BLF
                  - gs1:AllergenTypeCode-BM
                  - gs1:AllergenTypeCode-BN
                  - gs1:AllergenTypeCode-BND
                  - gs1:AllergenTypeCode-BO
                  - gs1:AllergenTypeCode-BP
                  - gs1:AllergenTypeCode-BQ
                  - gs1:AllergenTypeCode-BR
                  - gs1:AllergenTypeCode-BRC
                  - gs1:AllergenTypeCode-BRM
                  - gs1:AllergenTypeCode-BS
                  - gs1:AllergenTypeCode-BWD
                  - gs1:AllergenTypeCode-CA
                  - gs1:AllergenTypeCode-CFD
                  - gs1:AllergenTypeCode-CFH
                  - gs1:AllergenTypeCode-CHB
                  - gs1:AllergenTypeCode-CHR
                  - gs1:AllergenTypeCode-CKF
                  - gs1:AllergenTypeCode-CL
                  - gs1:AllergenTypeCode-CLM
                  - gs1:AllergenTypeCode-CM
                  - gs1:AllergenTypeCode-CN
                  - gs1:AllergenTypeCode-CO
                  - gs1:AllergenTypeCode-COK
                  - gs1:AllergenTypeCode-CON
                  - gs1:AllergenTypeCode-CS
                  - gs1:AllergenTypeCode-CSC
                  - gs1:AllergenTypeCode-CT
                  - gs1:AllergenTypeCode-DA
                  - gs1:AllergenTypeCode-DMF
                  - gs1:AllergenTypeCode-DP
                  - gs1:AllergenTypeCode-DYF
                  - gs1:AllergenTypeCode-EG
                  - gs1:AllergenTypeCode-EOD
                  - gs1:AllergenTypeCode-EP
                  - gs1:AllergenTypeCode-EV
                  - gs1:AllergenTypeCode-FA
                  - gs1:AllergenTypeCode-FH
                  - gs1:AllergenTypeCode-FT
                  - gs1:AllergenTypeCode-GB
                  - gs1:AllergenTypeCode-GE
                  - gs1:AllergenTypeCode-GK
                  - gs1:AllergenTypeCode-GL
                  - gs1:AllergenTypeCode-GO
                  - gs1:AllergenTypeCode-GOM
                  - gs1:AllergenTypeCode-GS
                  - gs1:AllergenTypeCode-GTD
                  - gs1:AllergenTypeCode-HB
                  - gs1:AllergenTypeCode-HC
                  - gs1:AllergenTypeCode-HD
                  - gs1:AllergenTypeCode-HE
                  - gs1:AllergenTypeCode-HH
                  - gs1:AllergenTypeCode-HN
                  - gs1:AllergenTypeCode-HP
                  - gs1:AllergenTypeCode-HX
                  - gs1:AllergenTypeCode-HY
                  - gs1:AllergenTypeCode-JCH
                  - gs1:AllergenTypeCode-JFD
                  - gs1:AllergenTypeCode-KWD
                  - gs1:AllergenTypeCode-LGD
                  - gs1:AllergenTypeCode-LMT
                  - gs1:AllergenTypeCode-LSN
                  - gs1:AllergenTypeCode-LX
                  - gs1:AllergenTypeCode-MAC
                  - gs1:AllergenTypeCode-MAL
                  - gs1:AllergenTypeCode-MFD
                  - gs1:AllergenTypeCode-MH
                  - gs1:AllergenTypeCode-MKF
                  - gs1:AllergenTypeCode-ML
                  - gs1:AllergenTypeCode-MM
                  - gs1:AllergenTypeCode-MMD
                  - gs1:AllergenTypeCode-MOD
                  - gs1:AllergenTypeCode-MSS
                  - gs1:AllergenTypeCode-NC
                  - gs1:AllergenTypeCode-NE
                  - gs1:AllergenTypeCode-NK
                  - gs1:AllergenTypeCode-NL
                  - gs1:AllergenTypeCode-NM
                  - gs1:AllergenTypeCode-NP
                  - gs1:AllergenTypeCode-NR
                  - gs1:AllergenTypeCode-NW
                  - gs1:AllergenTypeCode-OCT
                  - gs1:AllergenTypeCode-OFD
                  - gs1:AllergenTypeCode-OGD
                  - gs1:AllergenTypeCode-ON
                  - gs1:AllergenTypeCode-ORR
                  - gs1:AllergenTypeCode-OYS
                  - gs1:AllergenTypeCode-PER
                  - gs1:AllergenTypeCode-PFD
                  - gs1:AllergenTypeCode-PGT
                  - gs1:AllergenTypeCode-PHD
                  - gs1:AllergenTypeCode-PLC
                  - gs1:AllergenTypeCode-PM
                  - gs1:AllergenTypeCode-PN
                  - gs1:AllergenTypeCode-PO
                  - gs1:AllergenTypeCode-POM
                  - gs1:AllergenTypeCode-PP
                  - gs1:AllergenTypeCode-PRG
                  - gs1:AllergenTypeCode-PS
                  - gs1:AllergenTypeCode-QUA
                  - gs1:AllergenTypeCode-ROF
                  - gs1:AllergenTypeCode-SA
                  - gs1:AllergenTypeCode-SAD
                  - gs1:AllergenTypeCode-SAR
                  - gs1:AllergenTypeCode-SB
                  - gs1:AllergenTypeCode-SC
                  - gs1:AllergenTypeCode-SCA
                  - gs1:AllergenTypeCode-SD
                  - gs1:AllergenTypeCode-SDF
                  - gs1:AllergenTypeCode-SE
                  - gs1:AllergenTypeCode-SF
                  - gs1:AllergenTypeCode-SFD
                  - gs1:AllergenTypeCode-SFT
                  - gs1:AllergenTypeCode-SG
                  - gs1:AllergenTypeCode-SH
                  - gs1:AllergenTypeCode-SHD
                  - gs1:AllergenTypeCode-SHK
                  - gs1:AllergenTypeCode-SI
                  - gs1:AllergenTypeCode-SJ
                  - gs1:AllergenTypeCode-SK
                  - gs1:AllergenTypeCode-SL
                  - gs1:AllergenTypeCode-SM
                  - gs1:AllergenTypeCode-SMF
                  - gs1:AllergenTypeCode-SMR
                  - gs1:AllergenTypeCode-SMT
                  - gs1:AllergenTypeCode-SN
                  - gs1:AllergenTypeCode-SO
                  - gs1:AllergenTypeCode-SP
                  - gs1:AllergenTypeCode-SPF
                  - gs1:AllergenTypeCode-SQU
                  - gs1:AllergenTypeCode-SR
                  - gs1:AllergenTypeCode-SS
                  - gs1:AllergenTypeCode-ST
                  - gs1:AllergenTypeCode-STG
                  - gs1:AllergenTypeCode-SU
                  - gs1:AllergenTypeCode-SW
                  - gs1:AllergenTypeCode-SX
                  - gs1:AllergenTypeCode-TA
                  - gs1:AllergenTypeCode-TD
                  - gs1:AllergenTypeCode-TFD
                  - gs1:AllergenTypeCode-TR
                  - gs1:AllergenTypeCode-TTD
                  - gs1:AllergenTypeCode-TUR
                  - gs1:AllergenTypeCode-UM
                  - gs1:AllergenTypeCode-UN
                  - gs1:AllergenTypeCode-UW
                  - gs1:AllergenTypeCode-WFD
                  - gs1:AllergenTypeCode-WHK
                  - gs1:AllergenTypeCode-WHT
                  - gs1:AllergenTypeCode-X99
                  - gs1:AllergenTypeCode-YMD
                  description: 'GS1 code list AllergenTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: Code specifying the type of allergen.
      description: Relates to details about allergens
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/hasAllergen
    hasBatchLotNumber:
      type: string
      description: The batch or lot number associates an item with information the manufacturer considers relevant for traceability of the trade item to which the element string is applied. The data may refer to the trade item itself or to items contained. The number may be, for example, a production lot number, a shift number, a machine number, a time, or an internal production code. In cases where the same product is manufactured in different locations the brand owner and the manufacturer are responsible for ensuring the non-duplication of batch/lot numbers for a GTIN. For the re-use of batch/lot numbers with a GTIN, sector-specific constraints need to be considered.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/hasBatchLotNumber
    hasSerialNumber:
      type: string
      description: A serial number is assigned to an entity for its lifetime. When combined with a GTIN, a serial number uniquely identifies an individual item. The serial number field is alphanumeric and may include all characters contained in figure 7.11-1. The brand owner and the manufacturer are responsible for ensuring the non-duplication of serial numbers for a GTIN. For the re-use of serial numbers with a GTIN, sector-specific constraints need to be considered.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/hasSerialNumber
    hasThirdPartyControlledSerialNumber:
      type: string
      description: This identifier is assigned to an entity for its lifetime. When combined with a GTIN, a TPX uniquely identifies an individual item and forms a unit pack Unique Identifier (upUI) for tobacco traceability per EU 2018/574. The serial number field is alphanumeric and may include all characters contained in figure 7.11-1. The Third Party determines the TPX, but the TPX shall begin with the ID Issuer Unique Identification Code (UIC), followed by GS1 UIC Extension 1, and GS1 UIC Extension 2.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/hasThirdPartyControlledSerialNumber
    healthClaimDescription:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: A description of health claims according to regulations of the target market.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/healthClaimDescription
    image:
      anyOf:
      - fileLanguageCode:
          type: string
          description: The specified language to which the digital asset is targeted. It is recommended to use the ISO 639-1 language code.
        filePixelHeight:
          type: integer
          description: The number of pixels along the vertical axis of the image.
        filePixelWidth:
          type: integer
          description: The number of pixels along the horizontal axis of the image.
        referencedFileEffectiveEndDateTime:
          type: string
          format: date-time
          description: The date upon which the target of this external link ceases to be effective for use.
        referencedFileEffectiveStartDateTime:
          type: string
          format: date-time
          description: The date upon which the target of this external link begins to be effective for use.
        referencedFileSize:
          anyOf:
          - type: object
            description: GS1 QuantitativeValue.
            properties:
              unitCode:
                type: string
                description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
              value:
                type: number
                description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          - type: array
            items:
              type: object
              description: GS1 QuantitativeValue.
              properties:
                unitCode:
                  type: string
                  description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                value:
                  type: number
                  description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          description: The size of the file as it is stored in an uncompressed format.
        referencedFileType:
          anyOf:
          - type: string
            enum:
            - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
            - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
            - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
            - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-AUDIO
            - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
            - gs1:ReferencedFileTypeCode-BARCODE
            - gs1:ReferencedFileTypeCode-CERTIFICATION
            - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
            - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
            - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
            - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
            - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
            - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
            - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
            - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
            - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
            - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-DOCUMENT
            - gs1:ReferencedFileTypeCode-DOP_SHEET
            - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
            - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
            - gs1:ReferencedFileTypeCode-ENERGY_LABEL
            - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
            - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
            - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
            - gs1:ReferencedFileTypeCode-IFU
            - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
            - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
            - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
            - gs1:ReferencedFileTypeCode-LOGO
            - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
            - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
            - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
            - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
            - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
            - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
            - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
            - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
            - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
            - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
            - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
            - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
            - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
            - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-PLANOGRAM
            - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
            - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
            - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
            - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
            - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
            - gs1:ReferencedFileTypeCode-QR_CODE
            - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
            - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
            - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
            - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
            - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
            - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
            - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
            - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
            - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
            - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
            - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
            - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
            - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
            - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
            - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
            - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
            - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
            - gs1:ReferencedFileTypeCode-VIDEO
            - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
            - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
            - gs1:ReferencedFileTypeCode-WEBSITE
            - gs1:ReferencedFileTypeCode-ZOOM_VIEW
            description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
              - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
              - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
              - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-AUDIO
              - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
              - gs1:ReferencedFileTypeCode-BARCODE
              - gs1:ReferencedFileTypeCode-CERTIFICATION
              - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
              - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
              - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
              - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
              - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
              - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
              - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
              - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
              - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
              - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-DOCUMENT
              - gs1:ReferencedFileTypeCode-DOP_SHEET
              - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
              - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
              - gs1:ReferencedFileTypeCode-ENERGY_LABEL
              - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
              - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
              - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
              - gs1:ReferencedFileTypeCode-IFU
              - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
              - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
              - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
              - gs1:ReferencedFileTypeCode-LOGO
              - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
              - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
              - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
              - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
              - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
              - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
              - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
              - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
              - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
              - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
              - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
              - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
              - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
              - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-PLANOGRAM
              - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
              - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
              - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
              - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
              - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
              - gs1:ReferencedFileTypeCode-QR_CODE
              - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
              - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
              - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
              - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
              - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
              - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
              - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
              - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
              - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
              - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
              - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
              - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
              - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
              - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
              - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
              - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
              - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
              - gs1:ReferencedFileTypeCode-VIDEO
              - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
              - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
              - gs1:ReferencedFileTypeCode-WEBSITE
              - gs1:ReferencedFileTypeCode-ZOOM_VIEW
              description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: A code indicating the purpose or role of file (not a MIME type) that is being referenced, for example PRODUCT_LABEL_IMAGE. This code is used when the purpose of a file is not specified in the property.
        referencedFileURL:
          type: string
          format: uri
          description: Simple text string that refers to a resource on the internet, URLs may refer to documents, resources, people, etc.
      - type: array
        items:
          type: object
          description: GS1 ReferencedFileDetails.
          properties:
            fileLanguageCode:
              type: string
              description: The specified language to which the digital asset is targeted. It is recommended to use the ISO 639-1 language code.
            filePixelHeight:
              type: integer
              description: The number of pixels along the vertical axis of the image.
            filePixelWidth:
              type: integer
              description: The number of pixels along the horizontal axis of the image.
            referencedFileEffectiveEndDateTime:
              type: string
              format: date-time
              description: The date upon which the target of this external link ceases to be effective for use.
            referencedFileEffectiveStartDateTime:
              type: string
              format: date-time
              description: The date upon which the target of this external link begins to be effective for use.
            referencedFileSize:
              anyOf:
              - type: object
                description: GS1 QuantitativeValue.
                properties:
                  unitCode:
                    type: string
                    description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                  value:
                    type: number
                    description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              - type: array
                items:
                  type: object
                  description: GS1 QuantitativeValue.
                  properties:
                    unitCode:
                      type: string
                      description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                    value:
                      type: number
                      description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              description: The size of the file as it is stored in an uncompressed format.
            referencedFileType:
              anyOf:
              - type: string
                enum:
                - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
                - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
                - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
                - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-AUDIO
                - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
                - gs1:ReferencedFileTypeCode-BARCODE
                - gs1:ReferencedFileTypeCode-CERTIFICATION
                - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
                - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
                - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
                - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
                - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
                - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
                - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
                - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
                - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
                - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-DOCUMENT
                - gs1:ReferencedFileTypeCode-DOP_SHEET
                - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
                - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
                - gs1:ReferencedFileTypeCode-ENERGY_LABEL
                - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
                - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
                - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
                - gs1:ReferencedFileTypeCode-IFU
                - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
                - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
                - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
                - gs1:ReferencedFileTypeCode-LOGO
                - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
                - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
                - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
                - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
                - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
                - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
                - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
                - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
                - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
                - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
                - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
                - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
                - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
                - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-PLANOGRAM
                - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
                - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
                - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
                - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
                - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
                - gs1:ReferencedFileTypeCode-QR_CODE
                - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
                - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
                - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
                - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
                - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
                - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
                - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
                - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
                - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
                - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
                - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
                - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
                - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
                - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
                - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
                - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
                - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
                - gs1:ReferencedFileTypeCode-VIDEO
                - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
                - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
                - gs1:ReferencedFileTypeCode-WEBSITE
                - gs1:ReferencedFileTypeCode-ZOOM_VIEW
                description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
                  - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
                  - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
                  - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-AUDIO
                  - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-BARCODE
                  - gs1:ReferencedFileTypeCode-CERTIFICATION
                  - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
                  - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
                  - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
                  - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
                  - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
                  - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
                  - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
                  - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
                  - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-DOCUMENT
                  - gs1:ReferencedFileTypeCode-DOP_SHEET
                  - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
                  - gs1:ReferencedFileTypeCode-ENERGY_LABEL
                  - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
                  - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
                  - gs1:ReferencedFileTypeCode-IFU
                  - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
                  - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
                  - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-LOGO
                  - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
                  - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
                  - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
                  - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
                  - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
                  - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
                  - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
                  - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
                  - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
                  - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
                  - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
                  - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-PLANOGRAM
                  - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
                  - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
                  - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
                  - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
                  - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
                  - gs1:ReferencedFileTypeCode-QR_CODE
                  - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
                  - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
                  - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
                  - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
                  - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
                  - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
                  - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
                  - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
                  - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
                  - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
                  - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
                  - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
                  - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
                  - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
                  - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
                  - gs1:ReferencedFileTypeCode-VIDEO
                  - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
                  - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
                  - gs1:ReferencedFileTypeCode-WEBSITE
                  - gs1:ReferencedFileTypeCode-ZOOM_VIEW
                  description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: A code indicating the purpose or role of file (not a MIME type) that is being referenced, for example PRODUCT_LABEL_IMAGE. This code is used when the purpose of a file is not specified in the property.
            referencedFileURL:
              type: string
              format: uri
              description: Simple text string that refers to a resource on the internet, URLs may refer to documents, resources, people, etc.
      description: Link to a file containing a visual representation of the product.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/image
    includedAccessories:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Any included object or device not part of the core product itself but which adds to its functionality or use.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/includedAccessories
    ingredient:
      anyOf:
      - ingredientContentPercentage:
          type: number
          description: Quantity of the ingredient contained in the product as a percentage of the total product ingredients. This is used in conjunction with ingredientName.
        ingredientName:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: Free text field describing an ingredient or ingredient group. Ingredients include any additives (colourings, preservatives, e-numbers, etc.) that are encompassed.
        ingredientSequence:
          type: integer
          description: Integer (1, 2, 3...) indicating the ingredient order by content percentage of the product. (major ingredient = 1, second ingredient = 2) etc.
      - type: array
        items:
          type: object
          description: GS1 FoodBeverageTobaccoIngredientDetails.
          properties:
            ingredientContentPercentage:
              type: number
              description: Quantity of the ingredient contained in the product as a percentage of the total product ingredients. This is used in conjunction with ingredientName.
            ingredientName:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: Free text field describing an ingredient or ingredient group. Ingredients include any additives (colourings, preservatives, e-numbers, etc.) that are encompassed.
            ingredientSequence:
              type: integer
              description: Integer (1, 2, 3...) indicating the ingredient order by content percentage of the product. (major ingredient = 1, second ingredient = 2) etc.
      description: Links to information about ingredients of a specific Food/Beverage/Tobacco product.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/ingredient
    ingredientOfConcern:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Indicates a claim to an ingredient, considered to be a concern for regulatory or other reasons, and which is 'contained' within the product but may not need to specify the amount whether approximate, or an accurate measurement be given.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/ingredientOfConcern
    ingredientStatement:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Information on the constituent ingredient make up of the product specified as one string.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/ingredientStatement
    inPackageDepth:
      anyOf:
      - unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 QuantitativeValue.
          properties:
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: The depth of the product in its packaging, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/inPackageDepth
    inPackageDiameter:
      anyOf:
      - unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 QuantitativeValue.
          properties:
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: The measurement of the diameter of the product in its package at its largest point. For example, 165 MMT.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/inPackageDiameter
    inPackageHeight:
      anyOf:
      - unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 QuantitativeValue.
          properties:
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: The height of the product in the package, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/inPackageHeight
    inPackageWidth:
      anyOf:
      - unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 QuantitativeValue.
          properties:
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: The width of the product in the package, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/inPackageWidth
    instructionsForUse:
      anyOf:
      - fileLanguageCode:
          type: string
          description: The specified language to which the digital asset is targeted. It is recommended to use the ISO 639-1 language code.
        filePixelHeight:
          type: integer
          description: The number of pixels along the vertical axis of the image.
        filePixelWidth:
          type: integer
          description: The number of pixels along the horizontal axis of the image.
        referencedFileEffectiveEndDateTime:
          type: string
          format: date-time
          description: The date upon which the target of this external link ceases to be effective for use.
        referencedFileEffectiveStartDateTime:
          type: string
          format: date-time
          description: The date upon which the target of this external link begins to be effective for use.
        referencedFileSize:
          anyOf:
          - type: object
            description: GS1 QuantitativeValue.
            properties:
              unitCode:
                type: string
                description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
              value:
                type: number
                description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          - type: array
            items:
              type: object
              description: GS1 QuantitativeValue.
              properties:
                unitCode:
                  type: string
                  description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                value:
                  type: number
                  description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          description: The size of the file as it is stored in an uncompressed format.
        referencedFileType:
          anyOf:
          - type: string
            enum:
            - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
            - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
            - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
            - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-AUDIO
            - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
            - gs1:ReferencedFileTypeCode-BARCODE
            - gs1:ReferencedFileTypeCode-CERTIFICATION
            - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
            - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
            - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
            - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
            - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
            - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
            - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
            - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
            - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
            - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-DOCUMENT
            - gs1:ReferencedFileTypeCode-DOP_SHEET
            - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
            - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
            - gs1:ReferencedFileTypeCode-ENERGY_LABEL
            - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
            - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
            - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
            - gs1:ReferencedFileTypeCode-IFU
            - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
            - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
            - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
            - gs1:ReferencedFileTypeCode-LOGO
            - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
            - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
            - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
            - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
            - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
            - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
            - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
            - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
            - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
            - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
            - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
            - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
            - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
            - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-PLANOGRAM
            - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
            - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
            - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
            - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
            - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
            - gs1:ReferencedFileTypeCode-QR_CODE
            - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
            - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
            - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
            - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
            - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
            - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
            - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
            - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
            - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
            - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
            - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
            - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
            - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
            - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
            - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
            - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
            - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
            - gs1:ReferencedFileTypeCode-VIDEO
            - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
            - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
            - gs1:ReferencedFileTypeCode-WEBSITE
            - gs1:ReferencedFileTypeCode-ZOOM_VIEW
            description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
              - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
              - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
              - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-AUDIO
              - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
              - gs1:ReferencedFileTypeCode-BARCODE
              - gs1:ReferencedFileTypeCode-CERTIFICATION
              - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
              - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
              - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
              - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
              - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
              - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
              - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
              - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
              - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
              - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-DOCUMENT
              - gs1:ReferencedFileTypeCode-DOP_SHEET
              - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
              - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
              - gs1:ReferencedFileTypeCode-ENERGY_LABEL
              - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
              - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
              - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
              - gs1:ReferencedFileTypeCode-IFU
              - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
              - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
              - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
              - gs1:ReferencedFileTypeCode-LOGO
              - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
              - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
              - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
              - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
              - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
              - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
              - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
              - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
              - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
              - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
              - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
              - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
              - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
              - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-PLANOGRAM
              - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
              - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
              - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
              - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
              - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
              - gs1:ReferencedFileTypeCode-QR_CODE
              - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
              - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
              - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
              - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
              - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
              - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
              - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
              - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
              - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
              - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
              - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
              - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
              - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
              - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
              - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
              - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
              - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
              - gs1:ReferencedFileTypeCode-VIDEO
              - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
              - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
              - gs1:ReferencedFileTypeCode-WEBSITE
              - gs1:ReferencedFileTypeCode-ZOOM_VIEW
              description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: A code indicating the purpose or role of file (not a MIME type) that is being referenced, for example PRODUCT_LABEL_IMAGE. This code is used when the purpose of a file is not specified in the property.
        referencedFileURL:
          type: string
          format: uri
          description: Simple text string that refers to a resource on the internet, URLs may refer to documents, resources, people, etc.
      - type: array
        items:
          type: object
          description: GS1 ReferencedFileDetails.
          properties:
            fileLanguageCode:
              type: string
              description: The specified language to which the digital asset is targeted. It is recommended to use the ISO 639-1 language code.
            filePixelHeight:
              type: integer
              description: The number of pixels along the vertical axis of the image.
            filePixelWidth:
              type: integer
              description: The number of pixels along the horizontal axis of the image.
            referencedFileEffectiveEndDateTime:
              type: string
              format: date-time
              description: The date upon which the target of this external link ceases to be effective for use.
            referencedFileEffectiveStartDateTime:
              type: string
              format: date-time
              description: The date upon which the target of this external link begins to be effective for use.
            referencedFileSize:
              anyOf:
              - type: object
                description: GS1 QuantitativeValue.
                properties:
                  unitCode:
                    type: string
                    description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                  value:
                    type: number
                    description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              - type: array
                items:
                  type: object
                  description: GS1 QuantitativeValue.
                  properties:
                    unitCode:
                      type: string
                      description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                    value:
                      type: number
                      description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              description: The size of the file as it is stored in an uncompressed format.
            referencedFileType:
              anyOf:
              - type: string
                enum:
                - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
                - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
                - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
                - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-AUDIO
                - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
                - gs1:ReferencedFileTypeCode-BARCODE
                - gs1:ReferencedFileTypeCode-CERTIFICATION
                - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
                - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
                - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
                - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
                - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
                - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
                - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
                - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
                - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
                - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-DOCUMENT
                - gs1:ReferencedFileTypeCode-DOP_SHEET
                - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
                - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
                - gs1:ReferencedFileTypeCode-ENERGY_LABEL
                - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
                - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
                - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
                - gs1:ReferencedFileTypeCode-IFU
                - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
                - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
                - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
                - gs1:ReferencedFileTypeCode-LOGO
                - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
                - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
                - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
                - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
                - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
                - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
                - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
                - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
                - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
                - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
                - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
                - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
                - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
                - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-PLANOGRAM
                - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
                - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
                - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
                - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
                - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
                - gs1:ReferencedFileTypeCode-QR_CODE
                - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
                - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
                - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
                - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
                - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
                - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
                - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
                - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
                - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
                - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
                - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
                - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
                - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
                - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
                - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
                - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
                - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
                - gs1:ReferencedFileTypeCode-VIDEO
                - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
                - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
                - gs1:ReferencedFileTypeCode-WEBSITE
                - gs1:ReferencedFileTypeCode-ZOOM_VIEW
                description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
                  - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
                  - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
                  - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-AUDIO
                  - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-BARCODE
                  - gs1:ReferencedFileTypeCode-CERTIFICATION
                  - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
                  - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
                  - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
                  - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
                  - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
                  - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
                  - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
                  - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
                  - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-DOCUMENT
                  - gs1:ReferencedFileTypeCode-DOP_SHEET
                  - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
                  - gs1:ReferencedFileTypeCode-ENERGY_LABEL
                  - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
                  - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
                  - gs1:ReferencedFileTypeCode-IFU
                  - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
                  - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
                  - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-LOGO
                  - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
                  - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
                  - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
                  - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
                  - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
                  - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
                  - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
                  - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
                  - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
                  - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
                  - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
                  - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-PLANOGRAM
                  - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
                  - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
                  - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
                  - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
                  - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
                  - gs1:ReferencedFileTypeCode-QR_CODE
                  - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
                  - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
                  - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
                  - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
                  - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
                  - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
                  - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
                  - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
                  - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
                  - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
                  - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
                  - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
                  - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
                  - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
                  - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
                  - gs1:ReferencedFileTypeCode-VIDEO
                  - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
                  - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
                  - gs1:ReferencedFileTypeCode-WEBSITE
                  - gs1:ReferencedFileTypeCode-ZOOM_VIEW
                  description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: A code indicating the purpose or role of file (not a MIME type) that is being referenced, for example PRODUCT_LABEL_IMAGE. This code is used when the purpose of a file is not specified in the property.
            referencedFileURL:
              type: string
              format: uri
              description: Simple text string that refers to a resource on the internet, URLs may refer to documents, resources, people, etc.
      description: Link to a file containing the Instructions For Use.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/instructionsForUse
    iodinePerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Iodine per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/iodinePerNutrientBasis
    ironPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Iron per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/ironPerNutrientBasis
    irradiatedCode:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Indicates if radiation has been applied to the product. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/irradiatedCode
    isInstant:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Determines whether the product is instant. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isInstant
    isProductRecalled:
      type: boolean
      description: An indicator for the product to determine if the Manufacturer or Supplier has recalled the product.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isProductRecalled
    isSliced:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Determines whether the product comes pre-sliced. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isSliced
    juiceContentPercent:
      type: number
      description: The fruit juice content of the product expressed as a percentage.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/juiceContentPercent
    jws:
      type: string
      format: uri
      description: A link to a JSON Web Signature
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/jws
    magnesiumPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Magnesium per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/magnesiumPerNutrientBasis
    manganesePerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Manganese per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/manganesePerNutrientBasis
    manufacturer:
      anyOf:
      - type: string
        format: uri
      - type: array
        items:
          type: string
          format: uri
      description: The organization that produces the item. Points to Organization entities.
      x-ngsi:
        type: Relationship
        model: https://ref.gs1.org/voc/manufacturer
    manufacturersWarranty:
      anyOf:
      - durationOfWarranty:
          anyOf:
          - type: object
            description: GS1 QuantitativeValue.
            properties:
              unitCode:
                type: string
                description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
              value:
                type: number
                description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          - type: array
            items:
              type: object
              description: GS1 QuantitativeValue.
              properties:
                unitCode:
                  type: string
                  description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                value:
                  type: number
                  description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          description: The time period that the warranty is valid within.
        warrantyScopeDescription:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: The description of warranty available for the product. Allows for the representation of the same value in different languages but not for multiple values.
      - type: array
        items:
          type: object
          description: GS1 WarrantyPromise.
          properties:
            durationOfWarranty:
              anyOf:
              - type: object
                description: GS1 QuantitativeValue.
                properties:
                  unitCode:
                    type: string
                    description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                  value:
                    type: number
                    description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              - type: array
                items:
                  type: object
                  description: GS1 QuantitativeValue.
                  properties:
                    unitCode:
                      type: string
                      description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                    value:
                      type: number
                      description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              description: The time period that the warranty is valid within.
            warrantyScopeDescription:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: The description of warranty available for the product. Allows for the representation of the same value in different languages but not for multiple values.
      description: The warranty associated with the product.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/manufacturersWarranty
    manufacturingPlant:
      anyOf:
      - type: string
        format: uri
      - type: array
        items:
          type: string
          format: uri
      description: A physical location consisting of one or more buildings with facilities for manufacturing. Points to Organization entities.
      x-ngsi:
        type: Relationship
        model: https://ref.gs1.org/voc/manufacturingPlant
    massPerUnitArea:
      type: object
      description: The mass per unit area of the item. This can be given using a number of different AI ranges that depend on the units in which the mass and area are measured.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/massPerUnitArea
      properties:
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
    molybdenumPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Molybdenum per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/molybdenumPerNutrientBasis
    monounsaturatedFatPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Monounsaturated fat per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/monounsaturatedFatPerNutrientBasis
    netArea:
      type: object
      description: The net area of the item. This can be given using a number of different AI ranges that depend on the units in which the area is measured.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/netArea
      properties:
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
    netContent:
      type: object
      description: The quantity of the product contained by a package, usually as claimed on the label. Indicates the net content of the total product. For fixed value products use the value claimed on the package, to avoid variable fill rate issue that arises with some product which are sold by volume or weight, and whose actual content may vary slightly from batch to batch.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/netContent
      properties:
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
    netWeight:
      type: object
      description: Used to identify the net weight of the product. Net Weight excludes all packaging material, including the packaging material of all lower-level GTINs. Example:11.5 kgm.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/netWeight
      properties:
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
    niacinPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Niacin per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/niacinPerNutrientBasis
    numberOfServingsPerPackage:
      type: number
      description: The total number of servings contained in the package.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/numberOfServingsPerPackage
    numberOfServingsPerPackageMeasurementPrecision:
      anyOf:
      - type: string
        enum:
        - gs1:MeasurementPrecisionCode-APPROXIMATELY
        - gs1:MeasurementPrecisionCode-EXACT
        - gs1:MeasurementPrecisionCode-LESS_THAN
        description: 'GS1 code list MeasurementPrecisionCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:MeasurementPrecisionCode-APPROXIMATELY
          - gs1:MeasurementPrecisionCode-EXACT
          - gs1:MeasurementPrecisionCode-LESS_THAN
          description: 'GS1 code list MeasurementPrecisionCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Code indicating whether the number of servings per package is exact or approximate. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/numberOfServingsPerPackageMeasurementPrecision
    numberOfServingsRangeDescription:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: A free text field specifying a range for the number of servings contained in the package.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/numberOfServingsRangeDescription
    nutrientBasisQuantity:
      anyOf:
      - unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 QuantitativeValue.
          properties:
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Quantity on which the nutrient information has been based; for example, per 100 grams. When specified, nutrientBasisQuantity establishes the basis for all contained nutrient records.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/nutrientBasisQuantity
    nutrientBasisQuantityType:
      anyOf:
      - type: string
        enum:
        - gs1:NutrientBasisQuantityCode-BY_MEASURE
        - gs1:NutrientBasisQuantityCode-BY_SERVING
        description: 'GS1 code list NutrientBasisQuantityCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NutrientBasisQuantityCode-BY_MEASURE
          - gs1:NutrientBasisQuantityCode-BY_SERVING
          description: 'GS1 code list NutrientBasisQuantityCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: The type of quantity specified in the nutrientBasisQuantity for example measurement, serving size, or container. This is used in conjunction with the nutrientBasisQuantity. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/nutrientBasisQuantityType
    nutrientMeasurementPrecision:
      anyOf:
      - type: string
        enum:
        - gs1:MeasurementPrecisionCode-APPROXIMATELY
        - gs1:MeasurementPrecisionCode-EXACT
        - gs1:MeasurementPrecisionCode-LESS_THAN
        description: 'GS1 code list MeasurementPrecisionCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:MeasurementPrecisionCode-APPROXIMATELY
          - gs1:MeasurementPrecisionCode-EXACT
          - gs1:MeasurementPrecisionCode-LESS_THAN
          description: 'GS1 code list MeasurementPrecisionCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: The Code indicating whether the specified nutrient content is exact or approximate. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/nutrientMeasurementPrecision
    nutritionalClaim:
      anyOf:
      - type: string
        enum:
        - gs1:NutritionalClaimTypeCode-ADDITIVE_FREE
        - gs1:NutritionalClaimTypeCode-ARTIFICIALLY_SWEETENED
        - gs1:NutritionalClaimTypeCode-CHOLESTEROL_FREE
        - gs1:NutritionalClaimTypeCode-COLOURING_AGENT_FREE
        - gs1:NutritionalClaimTypeCode-CONTAINS_GLYZYRRHIZIN
        - gs1:NutritionalClaimTypeCode-CONTAINS_LIQUORICE
        - gs1:NutritionalClaimTypeCode-CONTAINS_SOY
        - gs1:NutritionalClaimTypeCode-EGG_FREE
        - gs1:NutritionalClaimTypeCode-ENERGY_FREE
        - gs1:NutritionalClaimTypeCode-ENERGY_REDUCED
        - gs1:NutritionalClaimTypeCode-ENRICHED_OR_FORTIFIED_IN_VITAMINS_AND_OR_MINERALS
        - gs1:NutritionalClaimTypeCode-FAT_FREE
        - gs1:NutritionalClaimTypeCode-FREE_FROM_GLUTEN
        - gs1:NutritionalClaimTypeCode-GUARANTEED_LACTOSE_FREE
        - gs1:NutritionalClaimTypeCode-HIGH_FIBRE
        - gs1:NutritionalClaimTypeCode-HIGH_PROTEIN
        - gs1:NutritionalClaimTypeCode-HIGH_VITAMINS_AND_OR_MINERALS
        - gs1:NutritionalClaimTypeCode-LACTOSE_FREE
        - gs1:NutritionalClaimTypeCode-LIGHT_LITE
        - gs1:NutritionalClaimTypeCode-LOW_ENERGY
        - gs1:NutritionalClaimTypeCode-LOW_FAT
        - gs1:NutritionalClaimTypeCode-LOW_LACTOSE
        - gs1:NutritionalClaimTypeCode-LOW_PROTEIN
        - gs1:NutritionalClaimTypeCode-LOW_SATURATED_FAT
        - gs1:NutritionalClaimTypeCode-LOW_SODIUM_SALT
        - gs1:NutritionalClaimTypeCode-LOW_SUGARS
        - gs1:NutritionalClaimTypeCode-MILK_FREE
        - gs1:NutritionalClaimTypeCode-MILK_PROTEIN_FREE
        - gs1:NutritionalClaimTypeCode-NATURAL_SOURCE_OF_VITAMINS_AND_OR_MINERALS
        - gs1:NutritionalClaimTypeCode-NON_ALCOHOLIC
        - gs1:NutritionalClaimTypeCode-NUT_FREE
        - gs1:NutritionalClaimTypeCode-PEANUT_FREE
        - gs1:NutritionalClaimTypeCode-PRESERVATIVE_FREE
        - gs1:NutritionalClaimTypeCode-SATURATED_FAT_FREE
        - gs1:NutritionalClaimTypeCode-SODIUM_FREE_OR_SALT_FREE
        - gs1:NutritionalClaimTypeCode-SOURCE_OF_FIBRE
        - gs1:NutritionalClaimTypeCode-SOURCE_OF_PROTEIN
        - gs1:NutritionalClaimTypeCode-SOY_FREE
        - gs1:NutritionalClaimTypeCode-STRONGLY_SALTED
        - gs1:NutritionalClaimTypeCode-SUGARS_FREE
        - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_AGAVE_SYRUP
        - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_CANE_SUGAR
        - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_CORN_SYRUP
        - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_FRUCTOSE
        - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_FRUIT_JUICE
        - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_FRUIT_SYRUP
        - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_HONEY
        - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_MALT
        - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_RAW_BEET_SUGAR
        - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_WHITE_SUGAR
        - gs1:NutritionalClaimTypeCode-VERY_LOW_GLUTEN
        - gs1:NutritionalClaimTypeCode-VERY_LOW_SODIUM_SALT
        - gs1:NutritionalClaimTypeCode-WHEAT_FREE
        - gs1:NutritionalClaimTypeCode-WITH_NO_ADDED_SUGARS
        description: 'GS1 code list NutritionalClaimTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NutritionalClaimTypeCode-ADDITIVE_FREE
          - gs1:NutritionalClaimTypeCode-ARTIFICIALLY_SWEETENED
          - gs1:NutritionalClaimTypeCode-CHOLESTEROL_FREE
          - gs1:NutritionalClaimTypeCode-COLOURING_AGENT_FREE
          - gs1:NutritionalClaimTypeCode-CONTAINS_GLYZYRRHIZIN
          - gs1:NutritionalClaimTypeCode-CONTAINS_LIQUORICE
          - gs1:NutritionalClaimTypeCode-CONTAINS_SOY
          - gs1:NutritionalClaimTypeCode-EGG_FREE
          - gs1:NutritionalClaimTypeCode-ENERGY_FREE
          - gs1:NutritionalClaimTypeCode-ENERGY_REDUCED
          - gs1:NutritionalClaimTypeCode-ENRICHED_OR_FORTIFIED_IN_VITAMINS_AND_OR_MINERALS
          - gs1:NutritionalClaimTypeCode-FAT_FREE
          - gs1:NutritionalClaimTypeCode-FREE_FROM_GLUTEN
          - gs1:NutritionalClaimTypeCode-GUARANTEED_LACTOSE_FREE
          - gs1:NutritionalClaimTypeCode-HIGH_FIBRE
          - gs1:NutritionalClaimTypeCode-HIGH_PROTEIN
          - gs1:NutritionalClaimTypeCode-HIGH_VITAMINS_AND_OR_MINERALS
          - gs1:NutritionalClaimTypeCode-LACTOSE_FREE
          - gs1:NutritionalClaimTypeCode-LIGHT_LITE
          - gs1:NutritionalClaimTypeCode-LOW_ENERGY
          - gs1:NutritionalClaimTypeCode-LOW_FAT
          - gs1:NutritionalClaimTypeCode-LOW_LACTOSE
          - gs1:NutritionalClaimTypeCode-LOW_PROTEIN
          - gs1:NutritionalClaimTypeCode-LOW_SATURATED_FAT
          - gs1:NutritionalClaimTypeCode-LOW_SODIUM_SALT
          - gs1:NutritionalClaimTypeCode-LOW_SUGARS
          - gs1:NutritionalClaimTypeCode-MILK_FREE
          - gs1:NutritionalClaimTypeCode-MILK_PROTEIN_FREE
          - gs1:NutritionalClaimTypeCode-NATURAL_SOURCE_OF_VITAMINS_AND_OR_MINERALS
          - gs1:NutritionalClaimTypeCode-NON_ALCOHOLIC
          - gs1:NutritionalClaimTypeCode-NUT_FREE
          - gs1:NutritionalClaimTypeCode-PEANUT_FREE
          - gs1:NutritionalClaimTypeCode-PRESERVATIVE_FREE
          - gs1:NutritionalClaimTypeCode-SATURATED_FAT_FREE
          - gs1:NutritionalClaimTypeCode-SODIUM_FREE_OR_SALT_FREE
          - gs1:NutritionalClaimTypeCode-SOURCE_OF_FIBRE
          - gs1:NutritionalClaimTypeCode-SOURCE_OF_PROTEIN
          - gs1:NutritionalClaimTypeCode-SOY_FREE
          - gs1:NutritionalClaimTypeCode-STRONGLY_SALTED
          - gs1:NutritionalClaimTypeCode-SUGARS_FREE
          - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_AGAVE_SYRUP
          - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_CANE_SUGAR
          - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_CORN_SYRUP
          - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_FRUCTOSE
          - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_FRUIT_JUICE
          - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_FRUIT_SYRUP
          - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_HONEY
          - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_MALT
          - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_RAW_BEET_SUGAR
          - gs1:NutritionalClaimTypeCode-SWEETENED_WITH_WHITE_SUGAR
          - gs1:NutritionalClaimTypeCode-VERY_LOW_GLUTEN
          - gs1:NutritionalClaimTypeCode-VERY_LOW_SODIUM_SALT
          - gs1:NutritionalClaimTypeCode-WHEAT_FREE
          - gs1:NutritionalClaimTypeCode-WITH_NO_ADDED_SUGARS
          description: 'GS1 code list NutritionalClaimTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Code indicating a nutritional claim applicable to the product, for example FAT_FREE. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/nutritionalClaim
    nutritionalClaimStatement:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Free text field for any additional nutritional claims.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/nutritionalClaimStatement
    organicClaim:
      anyOf:
      - organicClaimAgency:
          type: string
          enum:
          - gs1:OrganicClaimAgencyCode-1
          - gs1:OrganicClaimAgencyCode-10
          - gs1:OrganicClaimAgencyCode-11
          - gs1:OrganicClaimAgencyCode-12
          - gs1:OrganicClaimAgencyCode-13
          - gs1:OrganicClaimAgencyCode-14
          - gs1:OrganicClaimAgencyCode-15
          - gs1:OrganicClaimAgencyCode-16
          - gs1:OrganicClaimAgencyCode-17
          - gs1:OrganicClaimAgencyCode-19
          - gs1:OrganicClaimAgencyCode-2
          - gs1:OrganicClaimAgencyCode-20
          - gs1:OrganicClaimAgencyCode-21
          - gs1:OrganicClaimAgencyCode-22
          - gs1:OrganicClaimAgencyCode-23
          - gs1:OrganicClaimAgencyCode-24
          - gs1:OrganicClaimAgencyCode-25
          - gs1:OrganicClaimAgencyCode-26
          - gs1:OrganicClaimAgencyCode-27
          - gs1:OrganicClaimAgencyCode-28
          - gs1:OrganicClaimAgencyCode-29
          - gs1:OrganicClaimAgencyCode-3
          - gs1:OrganicClaimAgencyCode-30
          - gs1:OrganicClaimAgencyCode-31
          - gs1:OrganicClaimAgencyCode-32
          - gs1:OrganicClaimAgencyCode-33
          - gs1:OrganicClaimAgencyCode-34
          - gs1:OrganicClaimAgencyCode-4
          - gs1:OrganicClaimAgencyCode-5
          - gs1:OrganicClaimAgencyCode-6
          - gs1:OrganicClaimAgencyCode-7
          - gs1:OrganicClaimAgencyCode-8
          - gs1:OrganicClaimAgencyCode-9
          - gs1:OrganicClaimAgencyCode-999
          description: A governing body that creates and maintains standards related to organic products.
        organicPercentClaim:
          type: number
          description: The percent of actual organic materials per weight of the product. This is usually claimed on the product.
      - type: array
        items:
          type: object
          description: GS1 OrganicClaimDetails.
          properties:
            organicClaimAgency:
              type: string
              enum:
              - gs1:OrganicClaimAgencyCode-1
              - gs1:OrganicClaimAgencyCode-10
              - gs1:OrganicClaimAgencyCode-11
              - gs1:OrganicClaimAgencyCode-12
              - gs1:OrganicClaimAgencyCode-13
              - gs1:OrganicClaimAgencyCode-14
              - gs1:OrganicClaimAgencyCode-15
              - gs1:OrganicClaimAgencyCode-16
              - gs1:OrganicClaimAgencyCode-17
              - gs1:OrganicClaimAgencyCode-19
              - gs1:OrganicClaimAgencyCode-2
              - gs1:OrganicClaimAgencyCode-20
              - gs1:OrganicClaimAgencyCode-21
              - gs1:OrganicClaimAgencyCode-22
              - gs1:OrganicClaimAgencyCode-23
              - gs1:OrganicClaimAgencyCode-24
              - gs1:OrganicClaimAgencyCode-25
              - gs1:OrganicClaimAgencyCode-26
              - gs1:OrganicClaimAgencyCode-27
              - gs1:OrganicClaimAgencyCode-28
              - gs1:OrganicClaimAgencyCode-29
              - gs1:OrganicClaimAgencyCode-3
              - gs1:OrganicClaimAgencyCode-30
              - gs1:OrganicClaimAgencyCode-31
              - gs1:OrganicClaimAgencyCode-32
              - gs1:OrganicClaimAgencyCode-33
              - gs1:OrganicClaimAgencyCode-34
              - gs1:OrganicClaimAgencyCode-4
              - gs1:OrganicClaimAgencyCode-5
              - gs1:OrganicClaimAgencyCode-6
              - gs1:OrganicClaimAgencyCode-7
              - gs1:OrganicClaimAgencyCode-8
              - gs1:OrganicClaimAgencyCode-9
              - gs1:OrganicClaimAgencyCode-999
              description: A governing body that creates and maintains standards related to organic products.
            organicPercentClaim:
              type: number
              description: The percent of actual organic materials per weight of the product. This is usually claimed on the product.
      description: Relates to an organic claim about the product
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/organicClaim
    outOfPackageDepth:
      anyOf:
      - unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 QuantitativeValue.
          properties:
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: The depth of the product out of its packaging, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/outOfPackageDepth
    outOfPackageDiameter:
      anyOf:
      - unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 QuantitativeValue.
          properties:
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: The measurement of the diameter of the product out of its package at its largest point. For example, 165 MMT.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/outOfPackageDiameter
    outOfPackageHeight:
      anyOf:
      - unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 QuantitativeValue.
          properties:
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: The height of the product out of the package, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/outOfPackageHeight
    outOfPackageWidth:
      anyOf:
      - unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 QuantitativeValue.
          properties:
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: The width of the product out of the package, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/outOfPackageWidth
    packaging:
      anyOf:
      - hasReturnablePackageDeposit:
          anyOf:
          - type: object
            description: GS1 ReturnablePackageDepositDetails.
            properties:
              returnablePackageDepositAmount:
                anyOf:
                - type: object
                  description: GS1 PriceSpecification.
                  properties:
                    dutyFeeTaxAmount:
                      type: number
                      description: The current tax or duty or fee amount applicable to the product, expressed as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency.
                    dutyFeeTaxDescription:
                      type: object
                      additionalProperties:
                        anyOf:
                        - type: string
                        - type: array
                          items:
                            type: string
                      description: A description of tax type for example Taxes sure les supports audio.
                    dutyFeeTaxRate:
                      type: number
                      description: The current tax or duty rate percentage applicable to the product.
                    maxPrice:
                      type: number
                      description: Provides a maximum price value as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency
                    minPrice:
                      type: number
                      description: Provides a minimum price value as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency
                    price:
                      type: number
                      description: Provides a price value as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency. The price value indicates the unit price unless the property gs1:eligibleQuantity is specified and indicates multiple units
                    priceCurrency:
                      type: string
                      description: A string value indicating a currency from ISO 4217 for example USD .
                    validFrom:
                      type: string
                      format: date-time
                      description: The effective start date of the price .
                    validThrough:
                      type: string
                      format: date-time
                      description: The effective end date of the price .
                - type: array
                  items:
                    type: object
                    description: GS1 PriceSpecification.
                    properties:
                      dutyFeeTaxAmount:
                        type: number
                        description: The current tax or duty or fee amount applicable to the product, expressed as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency.
                      dutyFeeTaxDescription:
                        type: object
                        additionalProperties:
                          anyOf:
                          - type: string
                          - type: array
                            items:
                              type: string
                        description: A description of tax type for example Taxes sure les supports audio.
                      dutyFeeTaxRate:
                        type: number
                        description: The current tax or duty rate percentage applicable to the product.
                      maxPrice:
                        type: number
                        description: Provides a maximum price value as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency
                      minPrice:
                        type: number
                        description: Provides a minimum price value as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency
                      price:
                        type: number
                        description: Provides a price value as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency. The price value indicates the unit price unless the property gs1:eligibleQuantity is specified and indicates multiple units
                      priceCurrency:
                        type: string
                        description: A string value indicating a currency from ISO 4217 for example USD .
                      validFrom:
                        type: string
                        format: date-time
                        description: The effective start date of the price .
                      validThrough:
                        type: string
                        format: date-time
                        description: The effective end date of the price .
                description: The monetary amount for the individual returnable package.
              returnablePackageDepositRegion:
                anyOf:
                - type: object
                  description: GS1 Country.
                  properties:
                    countryCode:
                      type: string
                      description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
                    countrySubdivisionCode:
                      type: string
                      description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
                - type: array
                  items:
                    type: object
                    description: GS1 Country.
                    properties:
                      countryCode:
                        type: string
                        description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
                      countrySubdivisionCode:
                        type: string
                        description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
                description: The geographic region associated with the returnable package deposit amount.
          - type: array
            items:
              type: object
              description: GS1 ReturnablePackageDepositDetails.
              properties:
                returnablePackageDepositAmount:
                  anyOf:
                  - type: object
                    description: GS1 PriceSpecification.
                    properties:
                      dutyFeeTaxAmount:
                        type: number
                        description: The current tax or duty or fee amount applicable to the product, expressed as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency.
                      dutyFeeTaxDescription:
                        type: object
                        additionalProperties:
                          anyOf:
                          - type: string
                          - type: array
                            items:
                              type: string
                        description: A description of tax type for example Taxes sure les supports audio.
                      dutyFeeTaxRate:
                        type: number
                        description: The current tax or duty rate percentage applicable to the product.
                      maxPrice:
                        type: number
                        description: Provides a maximum price value as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency
                      minPrice:
                        type: number
                        description: Provides a minimum price value as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency
                      price:
                        type: number
                        description: Provides a price value as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency. The price value indicates the unit price unless the property gs1:eligibleQuantity is specified and indicates multiple units
                      priceCurrency:
                        type: string
                        description: A string value indicating a currency from ISO 4217 for example USD .
                      validFrom:
                        type: string
                        format: date-time
                        description: The effective start date of the price .
                      validThrough:
                        type: string
                        format: date-time
                        description: The effective end date of the price .
                  - type: array
                    items: {}
                  description: The monetary amount for the individual returnable package.
                returnablePackageDepositRegion:
                  anyOf:
                  - type: object
                    description: GS1 Country.
                    properties:
                      countryCode:
                        type: string
                        description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
                      countrySubdivisionCode:
                        type: string
                        description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
                  - type: array
                    items: {}
                  description: The geographic region associated with the returnable package deposit amount.
          description: links to details of amounts refunded for returnable package in a specified region.
        packagingFeature:
          anyOf:
          - type: string
            enum:
            - gs1:PackagingFeatureCode-BASE
            - gs1:PackagingFeatureCode-BEAM
            - gs1:PackagingFeatureCode-BUNG_SEAL
            - gs1:PackagingFeatureCode-CAP
            - gs1:PackagingFeatureCode-CARRIER
            - gs1:PackagingFeatureCode-CONSUMPTION_UTENSIL
            - gs1:PackagingFeatureCode-CORE
            - gs1:PackagingFeatureCode-CREEL
            - gs1:PackagingFeatureCode-EDGE_PROTECTION
            - gs1:PackagingFeatureCode-HANDLE
            - gs1:PackagingFeatureCode-INNER_CONTAINER
            - gs1:PackagingFeatureCode-INTERNAL_DIVIDER
            - gs1:PackagingFeatureCode-LABEL
            - gs1:PackagingFeatureCode-LID
            - gs1:PackagingFeatureCode-LINER
            - gs1:PackagingFeatureCode-LUG
            - gs1:PackagingFeatureCode-NESTING_EDGE
            - gs1:PackagingFeatureCode-PEG
            - gs1:PackagingFeatureCode-PULL_OFF_TAB
            - gs1:PackagingFeatureCode-RING_HOLDER
            - gs1:PackagingFeatureCode-RIVET
            - gs1:PackagingFeatureCode-SLEEVE
            - gs1:PackagingFeatureCode-SPOUT
            - gs1:PackagingFeatureCode-TAG
            - gs1:PackagingFeatureCode-WICKER_OUTER_CONTAINER
            - gs1:PackagingFeatureCode-WRAP
            description: 'GS1 code list PackagingFeatureCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:PackagingFeatureCode-BASE
              - gs1:PackagingFeatureCode-BEAM
              - gs1:PackagingFeatureCode-BUNG_SEAL
              - gs1:PackagingFeatureCode-CAP
              - gs1:PackagingFeatureCode-CARRIER
              - gs1:PackagingFeatureCode-CONSUMPTION_UTENSIL
              - gs1:PackagingFeatureCode-CORE
              - gs1:PackagingFeatureCode-CREEL
              - gs1:PackagingFeatureCode-EDGE_PROTECTION
              - gs1:PackagingFeatureCode-HANDLE
              - gs1:PackagingFeatureCode-INNER_CONTAINER
              - gs1:PackagingFeatureCode-INTERNAL_DIVIDER
              - gs1:PackagingFeatureCode-LABEL
              - gs1:PackagingFeatureCode-LID
              - gs1:PackagingFeatureCode-LINER
              - gs1:PackagingFeatureCode-LUG
              - gs1:PackagingFeatureCode-NESTING_EDGE
              - gs1:PackagingFeatureCode-PEG
              - gs1:PackagingFeatureCode-PULL_OFF_TAB
              - gs1:PackagingFeatureCode-RING_HOLDER
              - gs1:PackagingFeatureCode-RIVET
              - gs1:PackagingFeatureCode-SLEEVE
              - gs1:PackagingFeatureCode-SPOUT
              - gs1:PackagingFeatureCode-TAG
              - gs1:PackagingFeatureCode-WICKER_OUTER_CONTAINER
              - gs1:PackagingFeatureCode-WRAP
              description: 'GS1 code list PackagingFeatureCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: Code indicating a feature that facilitates the usage of the product by the consumer, for example a handle. Packaging features do not affect the core composition of the packaging type nor modify its usage.
        packagingFunction:
          anyOf:
          - type: string
            enum:
            - gs1:PackagingFunctionCode-ANTISEPTIC
            - gs1:PackagingFunctionCode-ANTI_TAMPERING
            - gs1:PackagingFunctionCode-COATED
            - gs1:PackagingFunctionCode-COMPRESSED
            - gs1:PackagingFunctionCode-DISPENSER
            - gs1:PackagingFunctionCode-GIFT_WRAPPED
            - gs1:PackagingFunctionCode-ISOTHERMIC
            - gs1:PackagingFunctionCode-MODIFIED_ATMOSPHERE
            - gs1:PackagingFunctionCode-OXYGEN_INFUSED
            - gs1:PackagingFunctionCode-PEEL_OFF
            - gs1:PackagingFunctionCode-PINPACK
            - gs1:PackagingFunctionCode-PROTECTED
            - gs1:PackagingFunctionCode-REINFORCED
            - gs1:PackagingFunctionCode-SIFT_PROOF
            - gs1:PackagingFunctionCode-TAMPER_EVIDENT
            - gs1:PackagingFunctionCode-WATER_RESISTANT
            description: 'GS1 code list PackagingFunctionCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:PackagingFunctionCode-ANTISEPTIC
              - gs1:PackagingFunctionCode-ANTI_TAMPERING
              - gs1:PackagingFunctionCode-COATED
              - gs1:PackagingFunctionCode-COMPRESSED
              - gs1:PackagingFunctionCode-DISPENSER
              - gs1:PackagingFunctionCode-GIFT_WRAPPED
              - gs1:PackagingFunctionCode-ISOTHERMIC
              - gs1:PackagingFunctionCode-MODIFIED_ATMOSPHERE
              - gs1:PackagingFunctionCode-OXYGEN_INFUSED
              - gs1:PackagingFunctionCode-PEEL_OFF
              - gs1:PackagingFunctionCode-PINPACK
              - gs1:PackagingFunctionCode-PROTECTED
              - gs1:PackagingFunctionCode-REINFORCED
              - gs1:PackagingFunctionCode-SIFT_PROOF
              - gs1:PackagingFunctionCode-TAMPER_EVIDENT
              - gs1:PackagingFunctionCode-WATER_RESISTANT
              description: 'GS1 code list PackagingFunctionCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: Code indicating specific functionality for packaging resulting from specific processes or features present in the packaging type,for example, ANTI_TAMPERING.
        packagingMaterial:
          anyOf:
          - type: object
            description: GS1 PackagingMaterialDetails.
            properties:
              packagingMaterialCompositionQuantity:
                anyOf:
                - type: object
                  description: GS1 QuantitativeValue.
                  properties:
                    unitCode:
                      type: string
                      description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                    value:
                      type: number
                      description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
                - type: array
                  items:
                    type: object
                    description: GS1 QuantitativeValue.
                    properties:
                      unitCode:
                        type: string
                        description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                      value:
                        type: number
                        description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
                description: The quantity of the packaging material of the product. Can be weight, volume or surface, can vary by country.
              packagingMaterialThickness:
                anyOf:
                - type: object
                  description: GS1 QuantitativeValue.
                  properties:
                    unitCode:
                      type: string
                      description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                    value:
                      type: number
                      description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
                - type: array
                  items:
                    type: object
                    description: GS1 QuantitativeValue.
                    properties:
                      unitCode:
                        type: string
                        description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                      value:
                        type: number
                        description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
                description: The thickness of a packaging material.
              packagingMaterialType:
                anyOf:
                - type: string
                  enum:
                  - gs1:PackagingMaterialTypeCode-BAMBOO
                  - gs1:PackagingMaterialTypeCode-CELLULOSE_HYDRATE
                  - gs1:PackagingMaterialTypeCode-CERAMIC
                  - gs1:PackagingMaterialTypeCode-CLOTH_OR_FABRIC
                  - gs1:PackagingMaterialTypeCode-COMPOSITE
                  - gs1:PackagingMaterialTypeCode-CORK_NATURAL
                  - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_DOUBLE_WALL
                  - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_OTHER
                  - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_SINGLE_WALL
                  - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_TRIPLE_WALL
                  - gs1:PackagingMaterialTypeCode-FIBRE_BURLAP
                  - gs1:PackagingMaterialTypeCode-FIBRE_COTTON
                  - gs1:PackagingMaterialTypeCode-FIBRE_FLAX
                  - gs1:PackagingMaterialTypeCode-FIBRE_HEMP
                  - gs1:PackagingMaterialTypeCode-FIBRE_JUTE
                  - gs1:PackagingMaterialTypeCode-FIBRE_OTHER
                  - gs1:PackagingMaterialTypeCode-FOAM
                  - gs1:PackagingMaterialTypeCode-GLASS
                  - gs1:PackagingMaterialTypeCode-GLASS_BOROSILICATE
                  - gs1:PackagingMaterialTypeCode-GLASS_COLOURED
                  - gs1:PackagingMaterialTypeCode-GLASS_CRYSTAL
                  - gs1:PackagingMaterialTypeCode-LAMINATED_CARTON
                  - gs1:PackagingMaterialTypeCode-METAL_ALUMINUM
                  - gs1:PackagingMaterialTypeCode-METAL_BRASS
                  - gs1:PackagingMaterialTypeCode-METAL_COMPOSITE
                  - gs1:PackagingMaterialTypeCode-METAL_IRON
                  - gs1:PackagingMaterialTypeCode-METAL_LEAD
                  - gs1:PackagingMaterialTypeCode-METAL_OTHER
                  - gs1:PackagingMaterialTypeCode-METAL_STAINLESS_STEEL
                  - gs1:PackagingMaterialTypeCode-METAL_STEEL
                  - gs1:PackagingMaterialTypeCode-METAL_TIN
                  - gs1:PackagingMaterialTypeCode-METAL_ZAMAC
                  - gs1:PackagingMaterialTypeCode-MINERAL_CALCIUM_CARBONATE
                  - gs1:PackagingMaterialTypeCode-MINERAL_OTHER
                  - gs1:PackagingMaterialTypeCode-MINERAL_TALC
                  - gs1:PackagingMaterialTypeCode-NATURAL_RUBBER
                  - gs1:PackagingMaterialTypeCode-OTHER
                  - gs1:PackagingMaterialTypeCode-PAPER_CORRUGATED
                  - gs1:PackagingMaterialTypeCode-PAPER_KRAFT
                  - gs1:PackagingMaterialTypeCode-PAPER_KRAFT_WET_STRENGTH
                  - gs1:PackagingMaterialTypeCode-PAPER_MOLDED_PULP
                  - gs1:PackagingMaterialTypeCode-PAPER_OTHER
                  - gs1:PackagingMaterialTypeCode-PAPER_PAPER
                  - gs1:PackagingMaterialTypeCode-PAPER_PAPERBOARD
                  - gs1:PackagingMaterialTypeCode-PAPER_RAYON
                  - gs1:PackagingMaterialTypeCode-PLANT_LEAVES
                  - gs1:PackagingMaterialTypeCode-PLASTIC_BIOPLASTIC
                  - gs1:PackagingMaterialTypeCode-PLASTIC_OTHER
                  - gs1:PackagingMaterialTypeCode-PLASTIC_THERMOPLASTICS
                  - gs1:PackagingMaterialTypeCode-POLYMER_APET
                  - gs1:PackagingMaterialTypeCode-POLYMER_BOPP
                  - gs1:PackagingMaterialTypeCode-POLYMER_CELLULOSE_ACETATE
                  - gs1:PackagingMaterialTypeCode-POLYMER_CPET
                  - gs1:PackagingMaterialTypeCode-POLYMER_EPE
                  - gs1:PackagingMaterialTypeCode-POLYMER_EPOXY
                  - gs1:PackagingMaterialTypeCode-POLYMER_EPS
                  - gs1:PackagingMaterialTypeCode-POLYMER_EVA
                  - gs1:PackagingMaterialTypeCode-POLYMER_EVOH
                  - gs1:PackagingMaterialTypeCode-POLYMER_HDPE
                  - gs1:PackagingMaterialTypeCode-POLYMER_IONOMER
                  - gs1:PackagingMaterialTypeCode-POLYMER_LDPE
                  - gs1:PackagingMaterialTypeCode-POLYMER_LLDPE
                  - gs1:PackagingMaterialTypeCode-POLYMER_MDPE
                  - gs1:PackagingMaterialTypeCode-POLYMER_MIX
                  - gs1:PackagingMaterialTypeCode-POLYMER_NYLON
                  - gs1:PackagingMaterialTypeCode-POLYMER_OPP
                  - gs1:PackagingMaterialTypeCode-POLYMER_OTHER
                  - gs1:PackagingMaterialTypeCode-POLYMER_PA
                  - gs1:PackagingMaterialTypeCode-POLYMER_PAN
                  - gs1:PackagingMaterialTypeCode-POLYMER_PC
                  - gs1:PackagingMaterialTypeCode-POLYMER_PCL
                  - gs1:PackagingMaterialTypeCode-POLYMER_PE
                  - gs1:PackagingMaterialTypeCode-POLYMER_PEN
                  - gs1:PackagingMaterialTypeCode-POLYMER_PET
                  - gs1:PackagingMaterialTypeCode-POLYMER_PETG
                  - gs1:PackagingMaterialTypeCode-POLYMER_PHA
                  - gs1:PackagingMaterialTypeCode-POLYMER_PLA
                  - gs1:PackagingMaterialTypeCode-POLYMER_PMMA
                  - gs1:PackagingMaterialTypeCode-POLYMER_POM
                  - gs1:PackagingMaterialTypeCode-POLYMER_PP
                  - gs1:PackagingMaterialTypeCode-POLYMER_PS
                  - gs1:PackagingMaterialTypeCode-POLYMER_PU
                  - gs1:PackagingMaterialTypeCode-POLYMER_PVA
                  - gs1:PackagingMaterialTypeCode-POLYMER_PVC
                  - gs1:PackagingMaterialTypeCode-POLYMER_PVDC
                  - gs1:PackagingMaterialTypeCode-POLYMER_SAN
                  - gs1:PackagingMaterialTypeCode-POLYMER_SILICONE
                  - gs1:PackagingMaterialTypeCode-POLYMER_TPS
                  - gs1:PackagingMaterialTypeCode-POLYMER_XPS
                  - gs1:PackagingMaterialTypeCode-RUBBER
                  - gs1:PackagingMaterialTypeCode-VINYL
                  - gs1:PackagingMaterialTypeCode-WOOD_HARDBOARD
                  - gs1:PackagingMaterialTypeCode-WOOD_HARDWOOD
                  - gs1:PackagingMaterialTypeCode-WOOD_MEDIUM_DENSITY_FIBREBOARD
                  - gs1:PackagingMaterialTypeCode-WOOD_ORIENTED_STRANDBOARD
                  - gs1:PackagingMaterialTypeCode-WOOD_OTHER
                  - gs1:PackagingMaterialTypeCode-WOOD_PARTICLE_BOARD
                  - gs1:PackagingMaterialTypeCode-WOOD_PLYWOOD
                  - gs1:PackagingMaterialTypeCode-WOOD_SOFTWOOD
                  description: 'GS1 code list PackagingMaterialTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
                - type: array
                  items:
                    type: string
                    enum:
                    - gs1:PackagingMaterialTypeCode-BAMBOO
                    - gs1:PackagingMaterialTypeCode-CELLULOSE_HYDRATE
                    - gs1:PackagingMaterialTypeCode-CERAMIC
                    - gs1:PackagingMaterialTypeCode-CLOTH_OR_FABRIC
                    - gs1:PackagingMaterialTypeCode-COMPOSITE
                    - gs1:PackagingMaterialTypeCode-CORK_NATURAL
                    - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_DOUBLE_WALL
                    - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_OTHER
                    - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_SINGLE_WALL
                    - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_TRIPLE_WALL
                    - gs1:PackagingMaterialTypeCode-FIBRE_BURLAP
                    - gs1:PackagingMaterialTypeCode-FIBRE_COTTON
                    - gs1:PackagingMaterialTypeCode-FIBRE_FLAX
                    - gs1:PackagingMaterialTypeCode-FIBRE_HEMP
                    - gs1:PackagingMaterialTypeCode-FIBRE_JUTE
                    - gs1:PackagingMaterialTypeCode-FIBRE_OTHER
                    - gs1:PackagingMaterialTypeCode-FOAM
                    - gs1:PackagingMaterialTypeCode-GLASS
                    - gs1:PackagingMaterialTypeCode-GLASS_BOROSILICATE
                    - gs1:PackagingMaterialTypeCode-GLASS_COLOURED
                    - gs1:PackagingMaterialTypeCode-GLASS_CRYSTAL
                    - gs1:PackagingMaterialTypeCode-LAMINATED_CARTON
                    - gs1:PackagingMaterialTypeCode-METAL_ALUMINUM
                    - gs1:PackagingMaterialTypeCode-METAL_BRASS
                    - gs1:PackagingMaterialTypeCode-METAL_COMPOSITE
                    - gs1:PackagingMaterialTypeCode-METAL_IRON
                    - gs1:PackagingMaterialTypeCode-METAL_LEAD
                    - gs1:PackagingMaterialTypeCode-METAL_OTHER
                    - gs1:PackagingMaterialTypeCode-METAL_STAINLESS_STEEL
                    - gs1:PackagingMaterialTypeCode-METAL_STEEL
                    - gs1:PackagingMaterialTypeCode-METAL_TIN
                    - gs1:PackagingMaterialTypeCode-METAL_ZAMAC
                    - gs1:PackagingMaterialTypeCode-MINERAL_CALCIUM_CARBONATE
                    - gs1:PackagingMaterialTypeCode-MINERAL_OTHER
                    - gs1:PackagingMaterialTypeCode-MINERAL_TALC
                    - gs1:PackagingMaterialTypeCode-NATURAL_RUBBER
                    - gs1:PackagingMaterialTypeCode-OTHER
                    - gs1:PackagingMaterialTypeCode-PAPER_CORRUGATED
                    - gs1:PackagingMaterialTypeCode-PAPER_KRAFT
                    - gs1:PackagingMaterialTypeCode-PAPER_KRAFT_WET_STRENGTH
                    - gs1:PackagingMaterialTypeCode-PAPER_MOLDED_PULP
                    - gs1:PackagingMaterialTypeCode-PAPER_OTHER
                    - gs1:PackagingMaterialTypeCode-PAPER_PAPER
                    - gs1:PackagingMaterialTypeCode-PAPER_PAPERBOARD
                    - gs1:PackagingMaterialTypeCode-PAPER_RAYON
                    - gs1:PackagingMaterialTypeCode-PLANT_LEAVES
                    - gs1:PackagingMaterialTypeCode-PLASTIC_BIOPLASTIC
                    - gs1:PackagingMaterialTypeCode-PLASTIC_OTHER
                    - gs1:PackagingMaterialTypeCode-PLASTIC_THERMOPLASTICS
                    - gs1:PackagingMaterialTypeCode-POLYMER_APET
                    - gs1:PackagingMaterialTypeCode-POLYMER_BOPP
                    - gs1:PackagingMaterialTypeCode-POLYMER_CELLULOSE_ACETATE
                    - gs1:PackagingMaterialTypeCode-POLYMER_CPET
                    - gs1:PackagingMaterialTypeCode-POLYMER_EPE
                    - gs1:PackagingMaterialTypeCode-POLYMER_EPOXY
                    - gs1:PackagingMaterialTypeCode-POLYMER_EPS
                    - gs1:PackagingMaterialTypeCode-POLYMER_EVA
                    - gs1:PackagingMaterialTypeCode-POLYMER_EVOH
                    - gs1:PackagingMaterialTypeCode-POLYMER_HDPE
                    - gs1:PackagingMaterialTypeCode-POLYMER_IONOMER
                    - gs1:PackagingMaterialTypeCode-POLYMER_LDPE
                    - gs1:PackagingMaterialTypeCode-POLYMER_LLDPE
                    - gs1:PackagingMaterialTypeCode-POLYMER_MDPE
                    - gs1:PackagingMaterialTypeCode-POLYMER_MIX
                    - gs1:PackagingMaterialTypeCode-POLYMER_NYLON
                    - gs1:PackagingMaterialTypeCode-POLYMER_OPP
                    - gs1:PackagingMaterialTypeCode-POLYMER_OTHER
                    - gs1:PackagingMaterialTypeCode-POLYMER_PA
                    - gs1:PackagingMaterialTypeCode-POLYMER_PAN
                    - gs1:PackagingMaterialTypeCode-POLYMER_PC
                    - gs1:PackagingMaterialTypeCode-POLYMER_PCL
                    - gs1:PackagingMaterialTypeCode-POLYMER_PE
                    - gs1:PackagingMaterialTypeCode-POLYMER_PEN
                    - gs1:PackagingMaterialTypeCode-POLYMER_PET
                    - gs1:PackagingMaterialTypeCode-POLYMER_PETG
                    - gs1:PackagingMaterialTypeCode-POLYMER_PHA
                    - gs1:PackagingMaterialTypeCode-POLYMER_PLA
                    - gs1:PackagingMaterialTypeCode-POLYMER_PMMA
                    - gs1:PackagingMaterialTypeCode-POLYMER_POM
                    - gs1:PackagingMaterialTypeCode-POLYMER_PP
                    - gs1:PackagingMaterialTypeCode-POLYMER_PS
                    - gs1:PackagingMaterialTypeCode-POLYMER_PU
                    - gs1:PackagingMaterialTypeCode-POLYMER_PVA
                    - gs1:PackagingMaterialTypeCode-POLYMER_PVC
                    - gs1:PackagingMaterialTypeCode-POLYMER_PVDC
                    - gs1:PackagingMaterialTypeCode-POLYMER_SAN
                    - gs1:PackagingMaterialTypeCode-POLYMER_SILICONE
                    - gs1:PackagingMaterialTypeCode-POLYMER_TPS
                    - gs1:PackagingMaterialTypeCode-POLYMER_XPS
                    - gs1:PackagingMaterialTypeCode-RUBBER
                    - gs1:PackagingMaterialTypeCode-VINYL
                    - gs1:PackagingMaterialTypeCode-WOOD_HARDBOARD
                    - gs1:PackagingMaterialTypeCode-WOOD_HARDWOOD
                    - gs1:PackagingMaterialTypeCode-WOOD_MEDIUM_DENSITY_FIBREBOARD
                    - gs1:PackagingMaterialTypeCode-WOOD_ORIENTED_STRANDBOARD
                    - gs1:PackagingMaterialTypeCode-WOOD_OTHER
                    - gs1:PackagingMaterialTypeCode-WOOD_PARTICLE_BOARD
                    - gs1:PackagingMaterialTypeCode-WOOD_PLYWOOD
                    - gs1:PackagingMaterialTypeCode-WOOD_SOFTWOOD
                    description: 'GS1 code list PackagingMaterialTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
                description: The materials used for the packaging of the product for example glass or plastic.
          - type: array
            items:
              type: object
              description: GS1 PackagingMaterialDetails.
              properties:
                packagingMaterialCompositionQuantity:
                  anyOf:
                  - type: object
                    description: GS1 QuantitativeValue.
                    properties:
                      unitCode:
                        type: string
                        description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                      value:
                        type: number
                        description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
                  - type: array
                    items: {}
                  description: The quantity of the packaging material of the product. Can be weight, volume or surface, can vary by country.
                packagingMaterialThickness:
                  anyOf:
                  - type: object
                    description: GS1 QuantitativeValue.
                    properties:
                      unitCode:
                        type: string
                        description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                      value:
                        type: number
                        description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
                  - type: array
                    items: {}
                  description: The thickness of a packaging material.
                packagingMaterialType:
                  anyOf:
                  - type: string
                    enum:
                    - gs1:PackagingMaterialTypeCode-BAMBOO
                    - gs1:PackagingMaterialTypeCode-CELLULOSE_HYDRATE
                    - gs1:PackagingMaterialTypeCode-CERAMIC
                    - gs1:PackagingMaterialTypeCode-CLOTH_OR_FABRIC
                    - gs1:PackagingMaterialTypeCode-COMPOSITE
                    - gs1:PackagingMaterialTypeCode-CORK_NATURAL
                    - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_DOUBLE_WALL
                    - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_OTHER
                    - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_SINGLE_WALL
                    - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_TRIPLE_WALL
                    - gs1:PackagingMaterialTypeCode-FIBRE_BURLAP
                    - gs1:PackagingMaterialTypeCode-FIBRE_COTTON
                    - gs1:PackagingMaterialTypeCode-FIBRE_FLAX
                    - gs1:PackagingMaterialTypeCode-FIBRE_HEMP
                    - gs1:PackagingMaterialTypeCode-FIBRE_JUTE
                    - gs1:PackagingMaterialTypeCode-FIBRE_OTHER
                    - gs1:PackagingMaterialTypeCode-FOAM
                    - gs1:PackagingMaterialTypeCode-GLASS
                    - gs1:PackagingMaterialTypeCode-GLASS_BOROSILICATE
                    - gs1:PackagingMaterialTypeCode-GLASS_COLOURED
                    - gs1:PackagingMaterialTypeCode-GLASS_CRYSTAL
                    - gs1:PackagingMaterialTypeCode-LAMINATED_CARTON
                    - gs1:PackagingMaterialTypeCode-METAL_ALUMINUM
                    - gs1:PackagingMaterialTypeCode-METAL_BRASS
                    - gs1:PackagingMaterialTypeCode-METAL_COMPOSITE
                    - gs1:PackagingMaterialTypeCode-METAL_IRON
                    - gs1:PackagingMaterialTypeCode-METAL_LEAD
                    - gs1:PackagingMaterialTypeCode-METAL_OTHER
                    - gs1:PackagingMaterialTypeCode-METAL_STAINLESS_STEEL
                    - gs1:PackagingMaterialTypeCode-METAL_STEEL
                    - gs1:PackagingMaterialTypeCode-METAL_TIN
                    - gs1:PackagingMaterialTypeCode-METAL_ZAMAC
                    - gs1:PackagingMaterialTypeCode-MINERAL_CALCIUM_CARBONATE
                    - gs1:PackagingMaterialTypeCode-MINERAL_OTHER
                    - gs1:PackagingMaterialTypeCode-MINERAL_TALC
                    - gs1:PackagingMaterialTypeCode-NATURAL_RUBBER
                    - gs1:PackagingMaterialTypeCode-OTHER
                    - gs1:PackagingMaterialTypeCode-PAPER_CORRUGATED
                    - gs1:PackagingMaterialTypeCode-PAPER_KRAFT
                    - gs1:PackagingMaterialTypeCode-PAPER_KRAFT_WET_STRENGTH
                    - gs1:PackagingMaterialTypeCode-PAPER_MOLDED_PULP
                    - gs1:PackagingMaterialTypeCode-PAPER_OTHER
                    - gs1:PackagingMaterialTypeCode-PAPER_PAPER
                    - gs1:PackagingMaterialTypeCode-PAPER_PAPERBOARD
                    - gs1:PackagingMaterialTypeCode-PAPER_RAYON
                    - gs1:PackagingMaterialTypeCode-PLANT_LEAVES
                    - gs1:PackagingMaterialTypeCode-PLASTIC_BIOPLASTIC
                    - gs1:PackagingMaterialTypeCode-PLASTIC_OTHER
                    - gs1:PackagingMaterialTypeCode-PLASTIC_THERMOPLASTICS
                    - gs1:PackagingMaterialTypeCode-POLYMER_APET
                    - gs1:PackagingMaterialTypeCode-POLYMER_BOPP
                    - gs1:PackagingMaterialTypeCode-POLYMER_CELLULOSE_ACETATE
                    - gs1:PackagingMaterialTypeCode-POLYMER_CPET
                    - gs1:PackagingMaterialTypeCode-POLYMER_EPE
                    - gs1:PackagingMaterialTypeCode-POLYMER_EPOXY
                    - gs1:PackagingMaterialTypeCode-POLYMER_EPS
                    - gs1:PackagingMaterialTypeCode-POLYMER_EVA
                    - gs1:PackagingMaterialTypeCode-POLYMER_EVOH
                    - gs1:PackagingMaterialTypeCode-POLYMER_HDPE
                    - gs1:PackagingMaterialTypeCode-POLYMER_IONOMER
                    - gs1:PackagingMaterialTypeCode-POLYMER_LDPE
                    - gs1:PackagingMaterialTypeCode-POLYMER_LLDPE
                    - gs1:PackagingMaterialTypeCode-POLYMER_MDPE
                    - gs1:PackagingMaterialTypeCode-POLYMER_MIX
                    - gs1:PackagingMaterialTypeCode-POLYMER_NYLON
                    - gs1:PackagingMaterialTypeCode-POLYMER_OPP
                    - gs1:PackagingMaterialTypeCode-POLYMER_OTHER
                    - gs1:PackagingMaterialTypeCode-POLYMER_PA
                    - gs1:PackagingMaterialTypeCode-POLYMER_PAN
                    - gs1:PackagingMaterialTypeCode-POLYMER_PC
                    - gs1:PackagingMaterialTypeCode-POLYMER_PCL
                    - gs1:PackagingMaterialTypeCode-POLYMER_PE
                    - gs1:PackagingMaterialTypeCode-POLYMER_PEN
                    - gs1:PackagingMaterialTypeCode-POLYMER_PET
                    - gs1:PackagingMaterialTypeCode-POLYMER_PETG
                    - gs1:PackagingMaterialTypeCode-POLYMER_PHA
                    - gs1:PackagingMaterialTypeCode-POLYMER_PLA
                    - gs1:PackagingMaterialTypeCode-POLYMER_PMMA
                    - gs1:PackagingMaterialTypeCode-POLYMER_POM
                    - gs1:PackagingMaterialTypeCode-POLYMER_PP
                    - gs1:PackagingMaterialTypeCode-POLYMER_PS
                    - gs1:PackagingMaterialTypeCode-POLYMER_PU
                    - gs1:PackagingMaterialTypeCode-POLYMER_PVA
                    - gs1:PackagingMaterialTypeCode-POLYMER_PVC
                    - gs1:PackagingMaterialTypeCode-POLYMER_PVDC
                    - gs1:PackagingMaterialTypeCode-POLYMER_SAN
                    - gs1:PackagingMaterialTypeCode-POLYMER_SILICONE
                    - gs1:PackagingMaterialTypeCode-POLYMER_TPS
                    - gs1:PackagingMaterialTypeCode-POLYMER_XPS
                    - gs1:PackagingMaterialTypeCode-RUBBER
                    - gs1:PackagingMaterialTypeCode-VINYL
                    - gs1:PackagingMaterialTypeCode-WOOD_HARDBOARD
                    - gs1:PackagingMaterialTypeCode-WOOD_HARDWOOD
                    - gs1:PackagingMaterialTypeCode-WOOD_MEDIUM_DENSITY_FIBREBOARD
                    - gs1:PackagingMaterialTypeCode-WOOD_ORIENTED_STRANDBOARD
                    - gs1:PackagingMaterialTypeCode-WOOD_OTHER
                    - gs1:PackagingMaterialTypeCode-WOOD_PARTICLE_BOARD
                    - gs1:PackagingMaterialTypeCode-WOOD_PLYWOOD
                    - gs1:PackagingMaterialTypeCode-WOOD_SOFTWOOD
                    description: 'GS1 code list PackagingMaterialTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
                  - type: array
                    items: {}
                  description: The materials used for the packaging of the product for example glass or plastic.
          description: links to details about packaging material type, quantity and thickness
        packagingRecyclingProcessType:
          anyOf:
          - type: string
            enum:
            - gs1:PackagingRecyclingProcessTypeCode-COMPOSTABLE
            - gs1:PackagingRecyclingProcessTypeCode-ENERGY_RECOVERABLE
            - gs1:PackagingRecyclingProcessTypeCode-RECYCLABLE
            - gs1:PackagingRecyclingProcessTypeCode-REUSABLE
            description: 'GS1 code list PackagingRecyclingProcessTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:PackagingRecyclingProcessTypeCode-COMPOSTABLE
              - gs1:PackagingRecyclingProcessTypeCode-ENERGY_RECOVERABLE
              - gs1:PackagingRecyclingProcessTypeCode-RECYCLABLE
              - gs1:PackagingRecyclingProcessTypeCode-REUSABLE
              description: 'GS1 code list PackagingRecyclingProcessTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: The process the packaging could undertake for recyclable & sustainability programs. Examples COMPOSTABLE, ENERGY_RECOVERABLE, REUSABLE.
        packagingRecyclingScheme:
          anyOf:
          - type: string
            enum:
            - gs1:PackagingRecyclingSchemeCode-ALKO
            - gs1:PackagingRecyclingSchemeCode-A_PULLO
            - gs1:PackagingRecyclingSchemeCode-EKO_PULLO
            - gs1:PackagingRecyclingSchemeCode-PALPA
            description: 'GS1 code list PackagingRecyclingSchemeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:PackagingRecyclingSchemeCode-ALKO
              - gs1:PackagingRecyclingSchemeCode-A_PULLO
              - gs1:PackagingRecyclingSchemeCode-EKO_PULLO
              - gs1:PackagingRecyclingSchemeCode-PALPA
              description: 'GS1 code list PackagingRecyclingSchemeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: A code indicating the recycling scheme the packaging of this product will fall within when recycled. Applies to recyclable packaging with or without deposit.
        packagingShape:
          anyOf:
          - type: string
            enum:
            - gs1:PackagingShapeCode-BAR
            - gs1:PackagingShapeCode-COIL
            - gs1:PackagingShapeCode-CONE
            - gs1:PackagingShapeCode-CYLINDRICAL
            - gs1:PackagingShapeCode-POLYGON
            - gs1:PackagingShapeCode-RECTANGULAR
            - gs1:PackagingShapeCode-SPHERICAL
            - gs1:PackagingShapeCode-TABLET
            - gs1:PackagingShapeCode-UNSPECIFIED
            description: 'GS1 code list PackagingShapeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:PackagingShapeCode-BAR
              - gs1:PackagingShapeCode-COIL
              - gs1:PackagingShapeCode-CONE
              - gs1:PackagingShapeCode-CYLINDRICAL
              - gs1:PackagingShapeCode-POLYGON
              - gs1:PackagingShapeCode-RECTANGULAR
              - gs1:PackagingShapeCode-SPHERICAL
              - gs1:PackagingShapeCode-TABLET
              - gs1:PackagingShapeCode-UNSPECIFIED
              description: 'GS1 code list PackagingShapeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: A code depicting the shape of a package for example CONE.
        packagingType:
          type: string
          description: The dominant means used to transport, store, handle or display the product as defined by the data source. This packaging is not used to describe any manufacturing process.Recommend to use UNECE Rec 21 codes.
      - type: array
        items:
          type: object
          description: GS1 PackagingDetails.
          properties:
            hasReturnablePackageDeposit:
              anyOf:
              - type: object
                description: GS1 ReturnablePackageDepositDetails.
                properties:
                  returnablePackageDepositAmount:
                    anyOf:
                    - type: object
                      description: GS1 PriceSpecification.
                      properties:
                        dutyFeeTaxAmount:
                          type: number
                          description: The current tax or duty or fee amount applicable to the product, expressed as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency.
                        dutyFeeTaxDescription:
                          type: object
                          additionalProperties:
                            anyOf:
                            - type: string
                            - type: array
                              items:
                                type: string
                          description: A description of tax type for example Taxes sure les supports audio.
                        dutyFeeTaxRate:
                          type: number
                          description: The current tax or duty rate percentage applicable to the product.
                        maxPrice:
                          type: number
                          description: Provides a maximum price value as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency
                        minPrice:
                          type: number
                          description: Provides a minimum price value as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency
                        price:
                          type: number
                          description: Provides a price value as a floating-point numeric value that is qualified by the corresponding currency. See also gs1:priceCurrency. The price value indicates the unit price unless the property gs1:eligibleQuantity is specified and indicates multiple units
                        priceCurrency:
                          type: string
                          description: A string value indicating a currency from ISO 4217 for example USD .
                        validFrom:
                          type: string
                          format: date-time
                          description: The effective start date of the price .
                        validThrough:
                          type: string
                          format: date-time
                          description: The effective end date of the price .
                    - type: array
                      items: {}
                    description: The monetary amount for the individual returnable package.
                  returnablePackageDepositRegion:
                    anyOf:
                    - type: object
                      description: GS1 Country.
                      properties:
                        countryCode:
                          type: string
                          description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
                        countrySubdivisionCode:
                          type: string
                          description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
                    - type: array
                      items: {}
                    description: The geographic region associated with the returnable package deposit amount.
              - type: array
                items:
                  type: object
                  description: GS1 ReturnablePackageDepositDetails.
                  properties:
                    returnablePackageDepositAmount:
                      anyOf:
                      - {}
                      - {}
                      description: The monetary amount for the individual returnable package.
                    returnablePackageDepositRegion:
                      anyOf:
                      - {}
                      - {}
                      description: The geographic region associated with the returnable package deposit amount.
              description: links to details of amounts refunded for returnable package in a specified region.
            packagingFeature:
              anyOf:
              - type: string
                enum:
                - gs1:PackagingFeatureCode-BASE
                - gs1:PackagingFeatureCode-BEAM
                - gs1:PackagingFeatureCode-BUNG_SEAL
                - gs1:PackagingFeatureCode-CAP
                - gs1:PackagingFeatureCode-CARRIER
                - gs1:PackagingFeatureCode-CONSUMPTION_UTENSIL
                - gs1:PackagingFeatureCode-CORE
                - gs1:PackagingFeatureCode-CREEL
                - gs1:PackagingFeatureCode-EDGE_PROTECTION
                - gs1:PackagingFeatureCode-HANDLE
                - gs1:PackagingFeatureCode-INNER_CONTAINER
                - gs1:PackagingFeatureCode-INTERNAL_DIVIDER
                - gs1:PackagingFeatureCode-LABEL
                - gs1:PackagingFeatureCode-LID
                - gs1:PackagingFeatureCode-LINER
                - gs1:PackagingFeatureCode-LUG
                - gs1:PackagingFeatureCode-NESTING_EDGE
                - gs1:PackagingFeatureCode-PEG
                - gs1:PackagingFeatureCode-PULL_OFF_TAB
                - gs1:PackagingFeatureCode-RING_HOLDER
                - gs1:PackagingFeatureCode-RIVET
                - gs1:PackagingFeatureCode-SLEEVE
                - gs1:PackagingFeatureCode-SPOUT
                - gs1:PackagingFeatureCode-TAG
                - gs1:PackagingFeatureCode-WICKER_OUTER_CONTAINER
                - gs1:PackagingFeatureCode-WRAP
                description: 'GS1 code list PackagingFeatureCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:PackagingFeatureCode-BASE
                  - gs1:PackagingFeatureCode-BEAM
                  - gs1:PackagingFeatureCode-BUNG_SEAL
                  - gs1:PackagingFeatureCode-CAP
                  - gs1:PackagingFeatureCode-CARRIER
                  - gs1:PackagingFeatureCode-CONSUMPTION_UTENSIL
                  - gs1:PackagingFeatureCode-CORE
                  - gs1:PackagingFeatureCode-CREEL
                  - gs1:PackagingFeatureCode-EDGE_PROTECTION
                  - gs1:PackagingFeatureCode-HANDLE
                  - gs1:PackagingFeatureCode-INNER_CONTAINER
                  - gs1:PackagingFeatureCode-INTERNAL_DIVIDER
                  - gs1:PackagingFeatureCode-LABEL
                  - gs1:PackagingFeatureCode-LID
                  - gs1:PackagingFeatureCode-LINER
                  - gs1:PackagingFeatureCode-LUG
                  - gs1:PackagingFeatureCode-NESTING_EDGE
                  - gs1:PackagingFeatureCode-PEG
                  - gs1:PackagingFeatureCode-PULL_OFF_TAB
                  - gs1:PackagingFeatureCode-RING_HOLDER
                  - gs1:PackagingFeatureCode-RIVET
                  - gs1:PackagingFeatureCode-SLEEVE
                  - gs1:PackagingFeatureCode-SPOUT
                  - gs1:PackagingFeatureCode-TAG
                  - gs1:PackagingFeatureCode-WICKER_OUTER_CONTAINER
                  - gs1:PackagingFeatureCode-WRAP
                  description: 'GS1 code list PackagingFeatureCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: Code indicating a feature that facilitates the usage of the product by the consumer, for example a handle. Packaging features do not affect the core composition of the packaging type nor modify its usage.
            packagingFunction:
              anyOf:
              - type: string
                enum:
                - gs1:PackagingFunctionCode-ANTISEPTIC
                - gs1:PackagingFunctionCode-ANTI_TAMPERING
                - gs1:PackagingFunctionCode-COATED
                - gs1:PackagingFunctionCode-COMPRESSED
                - gs1:PackagingFunctionCode-DISPENSER
                - gs1:PackagingFunctionCode-GIFT_WRAPPED
                - gs1:PackagingFunctionCode-ISOTHERMIC
                - gs1:PackagingFunctionCode-MODIFIED_ATMOSPHERE
                - gs1:PackagingFunctionCode-OXYGEN_INFUSED
                - gs1:PackagingFunctionCode-PEEL_OFF
                - gs1:PackagingFunctionCode-PINPACK
                - gs1:PackagingFunctionCode-PROTECTED
                - gs1:PackagingFunctionCode-REINFORCED
                - gs1:PackagingFunctionCode-SIFT_PROOF
                - gs1:PackagingFunctionCode-TAMPER_EVIDENT
                - gs1:PackagingFunctionCode-WATER_RESISTANT
                description: 'GS1 code list PackagingFunctionCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:PackagingFunctionCode-ANTISEPTIC
                  - gs1:PackagingFunctionCode-ANTI_TAMPERING
                  - gs1:PackagingFunctionCode-COATED
                  - gs1:PackagingFunctionCode-COMPRESSED
                  - gs1:PackagingFunctionCode-DISPENSER
                  - gs1:PackagingFunctionCode-GIFT_WRAPPED
                  - gs1:PackagingFunctionCode-ISOTHERMIC
                  - gs1:PackagingFunctionCode-MODIFIED_ATMOSPHERE
                  - gs1:PackagingFunctionCode-OXYGEN_INFUSED
                  - gs1:PackagingFunctionCode-PEEL_OFF
                  - gs1:PackagingFunctionCode-PINPACK
                  - gs1:PackagingFunctionCode-PROTECTED
                  - gs1:PackagingFunctionCode-REINFORCED
                  - gs1:PackagingFunctionCode-SIFT_PROOF
                  - gs1:PackagingFunctionCode-TAMPER_EVIDENT
                  - gs1:PackagingFunctionCode-WATER_RESISTANT
                  description: 'GS1 code list PackagingFunctionCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: Code indicating specific functionality for packaging resulting from specific processes or features present in the packaging type,for example, ANTI_TAMPERING.
            packagingMaterial:
              anyOf:
              - type: object
                description: GS1 PackagingMaterialDetails.
                properties:
                  packagingMaterialCompositionQuantity:
                    anyOf:
                    - type: object
                      description: GS1 QuantitativeValue.
                      properties:
                        unitCode:
                          type: string
                          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                        value:
                          type: number
                          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
                    - type: array
                      items: {}
                    description: The quantity of the packaging material of the product. Can be weight, volume or surface, can vary by country.
                  packagingMaterialThickness:
                    anyOf:
                    - type: object
                      description: GS1 QuantitativeValue.
                      properties:
                        unitCode:
                          type: string
                          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                        value:
                          type: number
                          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
                    - type: array
                      items: {}
                    description: The thickness of a packaging material.
                  packagingMaterialType:
                    anyOf:
                    - type: string
                      enum:
                      - gs1:PackagingMaterialTypeCode-BAMBOO
                      - gs1:PackagingMaterialTypeCode-CELLULOSE_HYDRATE
                      - gs1:PackagingMaterialTypeCode-CERAMIC
                      - gs1:PackagingMaterialTypeCode-CLOTH_OR_FABRIC
                      - gs1:PackagingMaterialTypeCode-COMPOSITE
                      - gs1:PackagingMaterialTypeCode-CORK_NATURAL
                      - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_DOUBLE_WALL
                      - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_OTHER
                      - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_SINGLE_WALL
                      - gs1:PackagingMaterialTypeCode-CORRUGATED_BOARD_TRIPLE_WALL
                      - gs1:PackagingMaterialTypeCode-FIBRE_BURLAP
                      - gs1:PackagingMaterialTypeCode-FIBRE_COTTON
                      - gs1:PackagingMaterialTypeCode-FIBRE_FLAX
                      - gs1:PackagingMaterialTypeCode-FIBRE_HEMP
                      - gs1:PackagingMaterialTypeCode-FIBRE_JUTE
                      - gs1:PackagingMaterialTypeCode-FIBRE_OTHER
                      - gs1:PackagingMaterialTypeCode-FOAM
                      - gs1:PackagingMaterialTypeCode-GLASS
                      - gs1:PackagingMaterialTypeCode-GLASS_BOROSILICATE
                      - gs1:PackagingMaterialTypeCode-GLASS_COLOURED
                      - gs1:PackagingMaterialTypeCode-GLASS_CRYSTAL
                      - gs1:PackagingMaterialTypeCode-LAMINATED_CARTON
                      - gs1:PackagingMaterialTypeCode-METAL_ALUMINUM
                      - gs1:PackagingMaterialTypeCode-METAL_BRASS
                      - gs1:PackagingMaterialTypeCode-METAL_COMPOSITE
                      - gs1:PackagingMaterialTypeCode-METAL_IRON
                      - gs1:PackagingMaterialTypeCode-METAL_LEAD
                      - gs1:PackagingMaterialTypeCode-METAL_OTHER
                      - gs1:PackagingMaterialTypeCode-METAL_STAINLESS_STEEL
                      - gs1:PackagingMaterialTypeCode-METAL_STEEL
                      - gs1:PackagingMaterialTypeCode-METAL_TIN
                      - gs1:PackagingMaterialTypeCode-METAL_ZAMAC
                      - gs1:PackagingMaterialTypeCode-MINERAL_CALCIUM_CARBONATE
                      - gs1:PackagingMaterialTypeCode-MINERAL_OTHER
                      - gs1:PackagingMaterialTypeCode-MINERAL_TALC
                      - gs1:PackagingMaterialTypeCode-NATURAL_RUBBER
                      - gs1:PackagingMaterialTypeCode-OTHER
                      - gs1:PackagingMaterialTypeCode-PAPER_CORRUGATED
                      - gs1:PackagingMaterialTypeCode-PAPER_KRAFT
                      - gs1:PackagingMaterialTypeCode-PAPER_KRAFT_WET_STRENGTH
                      - gs1:PackagingMaterialTypeCode-PAPER_MOLDED_PULP
                      - gs1:PackagingMaterialTypeCode-PAPER_OTHER
                      - gs1:PackagingMaterialTypeCode-PAPER_PAPER
                      - gs1:PackagingMaterialTypeCode-PAPER_PAPERBOARD
                      - gs1:PackagingMaterialTypeCode-PAPER_RAYON
                      - gs1:PackagingMaterialTypeCode-PLANT_LEAVES
                      - gs1:PackagingMaterialTypeCode-PLASTIC_BIOPLASTIC
                      - gs1:PackagingMaterialTypeCode-PLASTIC_OTHER
                      - gs1:PackagingMaterialTypeCode-PLASTIC_THERMOPLASTICS
                      - gs1:PackagingMaterialTypeCode-POLYMER_APET
                      - gs1:PackagingMaterialTypeCode-POLYMER_BOPP
                      - gs1:PackagingMaterialTypeCode-POLYMER_CELLULOSE_ACETATE
                      - gs1:PackagingMaterialTypeCode-POLYMER_CPET
                      - gs1:PackagingMaterialTypeCode-POLYMER_EPE
                      - gs1:PackagingMaterialTypeCode-POLYMER_EPOXY
                      - gs1:PackagingMaterialTypeCode-POLYMER_EPS
                      - gs1:PackagingMaterialTypeCode-POLYMER_EVA
                      - gs1:PackagingMaterialTypeCode-POLYMER_EVOH
                      - gs1:PackagingMaterialTypeCode-POLYMER_HDPE
                      - gs1:PackagingMaterialTypeCode-POLYMER_IONOMER
                      - gs1:PackagingMaterialTypeCode-POLYMER_LDPE
                      - gs1:PackagingMaterialTypeCode-POLYMER_LLDPE
                      - gs1:PackagingMaterialTypeCode-POLYMER_MDPE
                      - gs1:PackagingMaterialTypeCode-POLYMER_MIX
                      - gs1:PackagingMaterialTypeCode-POLYMER_NYLON
                      - gs1:PackagingMaterialTypeCode-POLYMER_OPP
                      - gs1:PackagingMaterialTypeCode-POLYMER_OTHER
                      - gs1:PackagingMaterialTypeCode-POLYMER_PA
                      - gs1:PackagingMaterialTypeCode-POLYMER_PAN
                      - gs1:PackagingMaterialTypeCode-POLYMER_PC
                      - gs1:PackagingMaterialTypeCode-POLYMER_PCL
                      - gs1:PackagingMaterialTypeCode-POLYMER_PE
                      - gs1:PackagingMaterialTypeCode-POLYMER_PEN
                      - gs1:PackagingMaterialTypeCode-POLYMER_PET
                      - gs1:PackagingMaterialTypeCode-POLYMER_PETG
                      - gs1:PackagingMaterialTypeCode-POLYMER_PHA
                      - gs1:PackagingMaterialTypeCode-POLYMER_PLA
                      - gs1:PackagingMaterialTypeCode-POLYMER_PMMA
                      - gs1:PackagingMaterialTypeCode-POLYMER_POM
                      - gs1:PackagingMaterialTypeCode-POLYMER_PP
                      - gs1:PackagingMaterialTypeCode-POLYMER_PS
                      - gs1:PackagingMaterialTypeCode-POLYMER_PU
                      - gs1:PackagingMaterialTypeCode-POLYMER_PVA
                      - gs1:PackagingMaterialTypeCode-POLYMER_PVC
                      - gs1:PackagingMaterialTypeCode-POLYMER_PVDC
                      - gs1:PackagingMaterialTypeCode-POLYMER_SAN
                      - gs1:PackagingMaterialTypeCode-POLYMER_SILICONE
                      - gs1:PackagingMaterialTypeCode-POLYMER_TPS
                      - gs1:PackagingMaterialTypeCode-POLYMER_XPS
                      - gs1:PackagingMaterialTypeCode-RUBBER
                      - gs1:PackagingMaterialTypeCode-VINYL
                      - gs1:PackagingMaterialTypeCode-WOOD_HARDBOARD
                      - gs1:PackagingMaterialTypeCode-WOOD_HARDWOOD
                      - gs1:PackagingMaterialTypeCode-WOOD_MEDIUM_DENSITY_FIBREBOARD
                      - gs1:PackagingMaterialTypeCode-WOOD_ORIENTED_STRANDBOARD
                      - gs1:PackagingMaterialTypeCode-WOOD_OTHER
                      - gs1:PackagingMaterialTypeCode-WOOD_PARTICLE_BOARD
                      - gs1:PackagingMaterialTypeCode-WOOD_PLYWOOD
                      - gs1:PackagingMaterialTypeCode-WOOD_SOFTWOOD
                      description: 'GS1 code list PackagingMaterialTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
                    - type: array
                      items: {}
                    description: The materials used for the packaging of the product for example glass or plastic.
              - type: array
                items:
                  type: object
                  description: GS1 PackagingMaterialDetails.
                  properties:
                    packagingMaterialCompositionQuantity:
                      anyOf:
                      - {}
                      - {}
                      description: The quantity of the packaging material of the product. Can be weight, volume or surface, can vary by country.
                    packagingMaterialThickness:
                      anyOf:
                      - {}
                      - {}
                      description: The thickness of a packaging material.
                    packagingMaterialType:
                      anyOf:
                      - {}
                      - {}
                      description: The materials used for the packaging of the product for example glass or plastic.
              description: links to details about packaging material type, quantity and thickness
            packagingRecyclingProcessType:
              anyOf:
              - type: string
                enum:
                - gs1:PackagingRecyclingProcessTypeCode-COMPOSTABLE
                - gs1:PackagingRecyclingProcessTypeCode-ENERGY_RECOVERABLE
                - gs1:PackagingRecyclingProcessTypeCode-RECYCLABLE
                - gs1:PackagingRecyclingProcessTypeCode-REUSABLE
                description: 'GS1 code list PackagingRecyclingProcessTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:PackagingRecyclingProcessTypeCode-COMPOSTABLE
                  - gs1:PackagingRecyclingProcessTypeCode-ENERGY_RECOVERABLE
                  - gs1:PackagingRecyclingProcessTypeCode-RECYCLABLE
                  - gs1:PackagingRecyclingProcessTypeCode-REUSABLE
                  description: 'GS1 code list PackagingRecyclingProcessTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: The process the packaging could undertake for recyclable & sustainability programs. Examples COMPOSTABLE, ENERGY_RECOVERABLE, REUSABLE.
            packagingRecyclingScheme:
              anyOf:
              - type: string
                enum:
                - gs1:PackagingRecyclingSchemeCode-ALKO
                - gs1:PackagingRecyclingSchemeCode-A_PULLO
                - gs1:PackagingRecyclingSchemeCode-EKO_PULLO
                - gs1:PackagingRecyclingSchemeCode-PALPA
                description: 'GS1 code list PackagingRecyclingSchemeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:PackagingRecyclingSchemeCode-ALKO
                  - gs1:PackagingRecyclingSchemeCode-A_PULLO
                  - gs1:PackagingRecyclingSchemeCode-EKO_PULLO
                  - gs1:PackagingRecyclingSchemeCode-PALPA
                  description: 'GS1 code list PackagingRecyclingSchemeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: A code indicating the recycling scheme the packaging of this product will fall within when recycled. Applies to recyclable packaging with or without deposit.
            packagingShape:
              anyOf:
              - type: string
                enum:
                - gs1:PackagingShapeCode-BAR
                - gs1:PackagingShapeCode-COIL
                - gs1:PackagingShapeCode-CONE
                - gs1:PackagingShapeCode-CYLINDRICAL
                - gs1:PackagingShapeCode-POLYGON
                - gs1:PackagingShapeCode-RECTANGULAR
                - gs1:PackagingShapeCode-SPHERICAL
                - gs1:PackagingShapeCode-TABLET
                - gs1:PackagingShapeCode-UNSPECIFIED
                description: 'GS1 code list PackagingShapeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:PackagingShapeCode-BAR
                  - gs1:PackagingShapeCode-COIL
                  - gs1:PackagingShapeCode-CONE
                  - gs1:PackagingShapeCode-CYLINDRICAL
                  - gs1:PackagingShapeCode-POLYGON
                  - gs1:PackagingShapeCode-RECTANGULAR
                  - gs1:PackagingShapeCode-SPHERICAL
                  - gs1:PackagingShapeCode-TABLET
                  - gs1:PackagingShapeCode-UNSPECIFIED
                  description: 'GS1 code list PackagingShapeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: A code depicting the shape of a package for example CONE.
            packagingType:
              type: string
              description: The dominant means used to transport, store, handle or display the product as defined by the data source. This packaging is not used to describe any manufacturing process.Recommend to use UNECE Rec 21 codes.
      description: Details on the packaging for a product including type, weight and materials.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/packaging
    packagingDate:
      type: string
      format: date
      description: The packaging date is the date when the goods were packed as determined by the packager. The date may refer to the trade item itself or to items contained.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/packagingDate
    packagingMarkedDietAllergenType:
      anyOf:
      - type: string
        enum:
        - gs1:PackagingMarkedDietAllergenCode-APPROVED_BY_ASTHMA_AND_ALLERGY_ASSOC
        - gs1:PackagingMarkedDietAllergenCode-APPROVED_FOR_TUBE_FEEDING
        - gs1:PackagingMarkedDietAllergenCode-BIOLOGICAL
        - gs1:PackagingMarkedDietAllergenCode-CALORIES_PER_PORTION
        - gs1:PackagingMarkedDietAllergenCode-CONTAINS_LATEX
        - gs1:PackagingMarkedDietAllergenCode-CONTAINS_PVC
        - gs1:PackagingMarkedDietAllergenCode-CONTAINS_PVC_WITHOUT_PHTHALATES
        - gs1:PackagingMarkedDietAllergenCode-CONTAINS_PVC_WITH_PHTHALATES
        - gs1:PackagingMarkedDietAllergenCode-DIET_PRODUCT_450_800_KCAL_PER_DAY
        - gs1:PackagingMarkedDietAllergenCode-DIET_PRODUCT_800_1200_KCAL_PER_DAY
        - gs1:PackagingMarkedDietAllergenCode-GEZONDE_KEUZE_KLAVERTJE
        - gs1:PackagingMarkedDietAllergenCode-HALAL
        - gs1:PackagingMarkedDietAllergenCode-IK_KIES_BEWUST
        - gs1:PackagingMarkedDietAllergenCode-KOSHER
        - gs1:PackagingMarkedDietAllergenCode-LACTASE_ENZYME
        - gs1:PackagingMarkedDietAllergenCode-LOW_ON_PHENYLALANINE
        - gs1:PackagingMarkedDietAllergenCode-LOW_ON_SUGAR
        - gs1:PackagingMarkedDietAllergenCode-MOTHERS_MILK_SUBSTITUTE
        - gs1:PackagingMarkedDietAllergenCode-NUTRITION_SUPPLEMENT
        - gs1:PackagingMarkedDietAllergenCode-NYCKELHAL_MARK
        - gs1:PackagingMarkedDietAllergenCode-VEGETARIAN
        description: 'GS1 code list PackagingMarkedDietAllergenCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:PackagingMarkedDietAllergenCode-APPROVED_BY_ASTHMA_AND_ALLERGY_ASSOC
          - gs1:PackagingMarkedDietAllergenCode-APPROVED_FOR_TUBE_FEEDING
          - gs1:PackagingMarkedDietAllergenCode-BIOLOGICAL
          - gs1:PackagingMarkedDietAllergenCode-CALORIES_PER_PORTION
          - gs1:PackagingMarkedDietAllergenCode-CONTAINS_LATEX
          - gs1:PackagingMarkedDietAllergenCode-CONTAINS_PVC
          - gs1:PackagingMarkedDietAllergenCode-CONTAINS_PVC_WITHOUT_PHTHALATES
          - gs1:PackagingMarkedDietAllergenCode-CONTAINS_PVC_WITH_PHTHALATES
          - gs1:PackagingMarkedDietAllergenCode-DIET_PRODUCT_450_800_KCAL_PER_DAY
          - gs1:PackagingMarkedDietAllergenCode-DIET_PRODUCT_800_1200_KCAL_PER_DAY
          - gs1:PackagingMarkedDietAllergenCode-GEZONDE_KEUZE_KLAVERTJE
          - gs1:PackagingMarkedDietAllergenCode-HALAL
          - gs1:PackagingMarkedDietAllergenCode-IK_KIES_BEWUST
          - gs1:PackagingMarkedDietAllergenCode-KOSHER
          - gs1:PackagingMarkedDietAllergenCode-LACTASE_ENZYME
          - gs1:PackagingMarkedDietAllergenCode-LOW_ON_PHENYLALANINE
          - gs1:PackagingMarkedDietAllergenCode-LOW_ON_SUGAR
          - gs1:PackagingMarkedDietAllergenCode-MOTHERS_MILK_SUBSTITUTE
          - gs1:PackagingMarkedDietAllergenCode-NUTRITION_SUPPLEMENT
          - gs1:PackagingMarkedDietAllergenCode-NYCKELHAL_MARK
          - gs1:PackagingMarkedDietAllergenCode-VEGETARIAN
          description: 'GS1 code list PackagingMarkedDietAllergenCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Indication of which dietary or allergen marks are on the package. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/packagingMarkedDietAllergenType
    packagingMarkedFreeFrom:
      anyOf:
      - type: string
        enum:
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_ARTIFICIAL_COLOURING
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_ARTIFICIAL_FLAVOURING
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_ARTIFICIAL_PRESERVATIVES
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_CHOLESTEROL
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_CLONED_FOOD
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_DAIRY
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_EGG
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_FISH
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_GLUTEN
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_LACTOSE
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_LATEX
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_LEGUME_PROTEIN
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_MILK
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_MILK_PROTEIN
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_NATURAL_GLUTEN
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_PEANUTS
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_PROTEIN
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_PVC
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_SOYA
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_SUGAR
        - gs1:PackagingMarkedFreeFromCode-FREE_FROM_TRANSFAT
        - gs1:PackagingMarkedFreeFromCode-REDUCED_LACTOSE
        - gs1:PackagingMarkedFreeFromCode-REDUCED_PROTEIN
        - gs1:PackagingMarkedFreeFromCode-REDUCED_TRANSFAT
        - gs1:PackagingMarkedFreeFromCode-VERY_LOW_GLUTEN
        - gs1:PackagingMarkedFreeFromCode-WITHOUT_ADDED_SALT
        - gs1:PackagingMarkedFreeFromCode-WITHOUT_ADDED_SUGAR
        - gs1:PackagingMarkedFreeFromCode-WITHOUT_ADDED_SWEETENER
        description: 'GS1 code list PackagingMarkedFreeFromCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_ARTIFICIAL_COLOURING
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_ARTIFICIAL_FLAVOURING
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_ARTIFICIAL_PRESERVATIVES
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_CHOLESTEROL
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_CLONED_FOOD
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_DAIRY
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_EGG
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_FISH
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_GLUTEN
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_LACTOSE
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_LATEX
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_LEGUME_PROTEIN
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_MILK
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_MILK_PROTEIN
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_NATURAL_GLUTEN
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_PEANUTS
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_PROTEIN
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_PVC
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_SOYA
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_SUGAR
          - gs1:PackagingMarkedFreeFromCode-FREE_FROM_TRANSFAT
          - gs1:PackagingMarkedFreeFromCode-REDUCED_LACTOSE
          - gs1:PackagingMarkedFreeFromCode-REDUCED_PROTEIN
          - gs1:PackagingMarkedFreeFromCode-REDUCED_TRANSFAT
          - gs1:PackagingMarkedFreeFromCode-VERY_LOW_GLUTEN
          - gs1:PackagingMarkedFreeFromCode-WITHOUT_ADDED_SALT
          - gs1:PackagingMarkedFreeFromCode-WITHOUT_ADDED_SUGAR
          - gs1:PackagingMarkedFreeFromCode-WITHOUT_ADDED_SWEETENER
          description: 'GS1 code list PackagingMarkedFreeFromCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Indication of the food ingredients that the package is marked free from. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/packagingMarkedFreeFrom
    packagingMarkedLabelAccreditation:
      anyOf:
      - type: string
        enum:
        - gs1:PackagingMarkedLabelAccreditationCode-AMA_ORGANIC_SEAL
        - gs1:PackagingMarkedLabelAccreditationCode-AUS_KAUP_ESTONIA
        - gs1:PackagingMarkedLabelAccreditationCode-BDIH_LOGO
        - gs1:PackagingMarkedLabelAccreditationCode-BETER_LEVEN_1_STER
        - gs1:PackagingMarkedLabelAccreditationCode-BETER_LEVEN_2_STER
        - gs1:PackagingMarkedLabelAccreditationCode-BETER_LEVEN_3_STER
        - gs1:PackagingMarkedLabelAccreditationCode-BIO_AUSTRIA_LABEL
        - gs1:PackagingMarkedLabelAccreditationCode-BIO_LABEL_GERMAN
        - gs1:PackagingMarkedLabelAccreditationCode-BIO_SUISSE_BUD_SEAL
        - gs1:PackagingMarkedLabelAccreditationCode-BLUE_ANGEL
        - gs1:PackagingMarkedLabelAccreditationCode-BORD_BIA_APPROVED
        - gs1:PackagingMarkedLabelAccreditationCode-BORD_BIA_APPROVED_MEAT
        - gs1:PackagingMarkedLabelAccreditationCode-BRA_MILJOVAL_LABEL_SWEDISH
        - gs1:PackagingMarkedLabelAccreditationCode-CROSSED_GRAIN_SYMBOL
        - gs1:PackagingMarkedLabelAccreditationCode-DEMETER_LABEL
        - gs1:PackagingMarkedLabelAccreditationCode-ECOCERT_CERTIFICATE
        - gs1:PackagingMarkedLabelAccreditationCode-ECO_LABEL_LADYBUG
        - gs1:PackagingMarkedLabelAccreditationCode-EC_NATIONAL_HEALTH_MARK
        - gs1:PackagingMarkedLabelAccreditationCode-EESTI_OKOMARK
        - gs1:PackagingMarkedLabelAccreditationCode-EESTI_PARIM_TOIDUAINE
        - gs1:PackagingMarkedLabelAccreditationCode-EKO
        - gs1:PackagingMarkedLabelAccreditationCode-EU_ECO_LABEL
        - gs1:PackagingMarkedLabelAccreditationCode-EU_ORGANIC_FARMING
        - gs1:PackagingMarkedLabelAccreditationCode-FAIR_TRADE_MARK
        - gs1:PackagingMarkedLabelAccreditationCode-FALKEN
        - gs1:PackagingMarkedLabelAccreditationCode-FINNISH_HEART_SYMBOL
        - gs1:PackagingMarkedLabelAccreditationCode-FOREST_STEWARDSHIP_COUNCIL_LABEL
        - gs1:PackagingMarkedLabelAccreditationCode-GMO_MARKED
        - gs1:PackagingMarkedLabelAccreditationCode-GOODS_FROM_FINLAND_BLUE_SWAN
        - gs1:PackagingMarkedLabelAccreditationCode-GREEN_DOT
        - gs1:PackagingMarkedLabelAccreditationCode-GREEN_RESTAURANT_ASSOCIATION_ENDORSED
        - gs1:PackagingMarkedLabelAccreditationCode-GREEN_SEAL_CERTIFIED
        - gs1:PackagingMarkedLabelAccreditationCode-GUARANTEED_IRISH
        - gs1:PackagingMarkedLabelAccreditationCode-KRAV_MARK
        - gs1:PackagingMarkedLabelAccreditationCode-LABEL_OF_THE_ALLERGY_AND_ASTHMA_FEDERATION
        - gs1:PackagingMarkedLabelAccreditationCode-LEAPING_BUNNY
        - gs1:PackagingMarkedLabelAccreditationCode-LOODUSSOBRALIK_TOODE_ESTONIA
        - gs1:PackagingMarkedLabelAccreditationCode-LOVE_IRISH_FOOD
        - gs1:PackagingMarkedLabelAccreditationCode-MADE_IN_FINLAND_FLAG_WITH_KEY
        - gs1:PackagingMarkedLabelAccreditationCode-MARINE_STEWARDSHIP_COUNCIL_LABEL
        - gs1:PackagingMarkedLabelAccreditationCode-MAX_HAVELAAR
        - gs1:PackagingMarkedLabelAccreditationCode-NATRUE_LABEL
        - gs1:PackagingMarkedLabelAccreditationCode-NYCKELHALET
        - gs1:PackagingMarkedLabelAccreditationCode-OEKO_TEX_LABEL
        - gs1:PackagingMarkedLabelAccreditationCode-OFFICIAL_ECO_LABEL_SUN
        - gs1:PackagingMarkedLabelAccreditationCode-PEFC
        - gs1:PackagingMarkedLabelAccreditationCode-PROTECTED_DESIGNATION_OF_ORIGIN
        - gs1:PackagingMarkedLabelAccreditationCode-PROTECTED_GEOGRAPHICAL_INDICATION
        - gs1:PackagingMarkedLabelAccreditationCode-PROTECTED_HARVEST_CERTIFIED
        - gs1:PackagingMarkedLabelAccreditationCode-QUALITY_MARK_IRELAND
        - gs1:PackagingMarkedLabelAccreditationCode-RAINFOREST_ALLIANCE
        - gs1:PackagingMarkedLabelAccreditationCode-SCHARRELVLEES
        - gs1:PackagingMarkedLabelAccreditationCode-SOIL_ASSOCIATION_ORGANIC_SYMBOL
        - gs1:PackagingMarkedLabelAccreditationCode-SUSTAINABLE_PALM_OIL_RSPO
        - gs1:PackagingMarkedLabelAccreditationCode-SVANEN
        - gs1:PackagingMarkedLabelAccreditationCode-SWEDISH_SEAL_OF_QUALITY
        - gs1:PackagingMarkedLabelAccreditationCode-TRADITIONAL_SPECIALTY_GUARANTEED
        - gs1:PackagingMarkedLabelAccreditationCode-TUNNUSTATUD_EESTI_MAITSE
        - gs1:PackagingMarkedLabelAccreditationCode-TUNNUSTATUD_MAITSE
        - gs1:PackagingMarkedLabelAccreditationCode-UNIQUELY_FINNISH
        - gs1:PackagingMarkedLabelAccreditationCode-USDA
        - gs1:PackagingMarkedLabelAccreditationCode-UTZ_CERTIFIED
        - gs1:PackagingMarkedLabelAccreditationCode-VAELG_FULDKORN_FORST
        - gs1:PackagingMarkedLabelAccreditationCode-WWF_PANDA_LABEL
        description: 'GS1 code list PackagingMarkedLabelAccreditationCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:PackagingMarkedLabelAccreditationCode-AMA_ORGANIC_SEAL
          - gs1:PackagingMarkedLabelAccreditationCode-AUS_KAUP_ESTONIA
          - gs1:PackagingMarkedLabelAccreditationCode-BDIH_LOGO
          - gs1:PackagingMarkedLabelAccreditationCode-BETER_LEVEN_1_STER
          - gs1:PackagingMarkedLabelAccreditationCode-BETER_LEVEN_2_STER
          - gs1:PackagingMarkedLabelAccreditationCode-BETER_LEVEN_3_STER
          - gs1:PackagingMarkedLabelAccreditationCode-BIO_AUSTRIA_LABEL
          - gs1:PackagingMarkedLabelAccreditationCode-BIO_LABEL_GERMAN
          - gs1:PackagingMarkedLabelAccreditationCode-BIO_SUISSE_BUD_SEAL
          - gs1:PackagingMarkedLabelAccreditationCode-BLUE_ANGEL
          - gs1:PackagingMarkedLabelAccreditationCode-BORD_BIA_APPROVED
          - gs1:PackagingMarkedLabelAccreditationCode-BORD_BIA_APPROVED_MEAT
          - gs1:PackagingMarkedLabelAccreditationCode-BRA_MILJOVAL_LABEL_SWEDISH
          - gs1:PackagingMarkedLabelAccreditationCode-CROSSED_GRAIN_SYMBOL
          - gs1:PackagingMarkedLabelAccreditationCode-DEMETER_LABEL
          - gs1:PackagingMarkedLabelAccreditationCode-ECOCERT_CERTIFICATE
          - gs1:PackagingMarkedLabelAccreditationCode-ECO_LABEL_LADYBUG
          - gs1:PackagingMarkedLabelAccreditationCode-EC_NATIONAL_HEALTH_MARK
          - gs1:PackagingMarkedLabelAccreditationCode-EESTI_OKOMARK
          - gs1:PackagingMarkedLabelAccreditationCode-EESTI_PARIM_TOIDUAINE
          - gs1:PackagingMarkedLabelAccreditationCode-EKO
          - gs1:PackagingMarkedLabelAccreditationCode-EU_ECO_LABEL
          - gs1:PackagingMarkedLabelAccreditationCode-EU_ORGANIC_FARMING
          - gs1:PackagingMarkedLabelAccreditationCode-FAIR_TRADE_MARK
          - gs1:PackagingMarkedLabelAccreditationCode-FALKEN
          - gs1:PackagingMarkedLabelAccreditationCode-FINNISH_HEART_SYMBOL
          - gs1:PackagingMarkedLabelAccreditationCode-FOREST_STEWARDSHIP_COUNCIL_LABEL
          - gs1:PackagingMarkedLabelAccreditationCode-GMO_MARKED
          - gs1:PackagingMarkedLabelAccreditationCode-GOODS_FROM_FINLAND_BLUE_SWAN
          - gs1:PackagingMarkedLabelAccreditationCode-GREEN_DOT
          - gs1:PackagingMarkedLabelAccreditationCode-GREEN_RESTAURANT_ASSOCIATION_ENDORSED
          - gs1:PackagingMarkedLabelAccreditationCode-GREEN_SEAL_CERTIFIED
          - gs1:PackagingMarkedLabelAccreditationCode-GUARANTEED_IRISH
          - gs1:PackagingMarkedLabelAccreditationCode-KRAV_MARK
          - gs1:PackagingMarkedLabelAccreditationCode-LABEL_OF_THE_ALLERGY_AND_ASTHMA_FEDERATION
          - gs1:PackagingMarkedLabelAccreditationCode-LEAPING_BUNNY
          - gs1:PackagingMarkedLabelAccreditationCode-LOODUSSOBRALIK_TOODE_ESTONIA
          - gs1:PackagingMarkedLabelAccreditationCode-LOVE_IRISH_FOOD
          - gs1:PackagingMarkedLabelAccreditationCode-MADE_IN_FINLAND_FLAG_WITH_KEY
          - gs1:PackagingMarkedLabelAccreditationCode-MARINE_STEWARDSHIP_COUNCIL_LABEL
          - gs1:PackagingMarkedLabelAccreditationCode-MAX_HAVELAAR
          - gs1:PackagingMarkedLabelAccreditationCode-NATRUE_LABEL
          - gs1:PackagingMarkedLabelAccreditationCode-NYCKELHALET
          - gs1:PackagingMarkedLabelAccreditationCode-OEKO_TEX_LABEL
          - gs1:PackagingMarkedLabelAccreditationCode-OFFICIAL_ECO_LABEL_SUN
          - gs1:PackagingMarkedLabelAccreditationCode-PEFC
          - gs1:PackagingMarkedLabelAccreditationCode-PROTECTED_DESIGNATION_OF_ORIGIN
          - gs1:PackagingMarkedLabelAccreditationCode-PROTECTED_GEOGRAPHICAL_INDICATION
          - gs1:PackagingMarkedLabelAccreditationCode-PROTECTED_HARVEST_CERTIFIED
          - gs1:PackagingMarkedLabelAccreditationCode-QUALITY_MARK_IRELAND
          - gs1:PackagingMarkedLabelAccreditationCode-RAINFOREST_ALLIANCE
          - gs1:PackagingMarkedLabelAccreditationCode-SCHARRELVLEES
          - gs1:PackagingMarkedLabelAccreditationCode-SOIL_ASSOCIATION_ORGANIC_SYMBOL
          - gs1:PackagingMarkedLabelAccreditationCode-SUSTAINABLE_PALM_OIL_RSPO
          - gs1:PackagingMarkedLabelAccreditationCode-SVANEN
          - gs1:PackagingMarkedLabelAccreditationCode-SWEDISH_SEAL_OF_QUALITY
          - gs1:PackagingMarkedLabelAccreditationCode-TRADITIONAL_SPECIALTY_GUARANTEED
          - gs1:PackagingMarkedLabelAccreditationCode-TUNNUSTATUD_EESTI_MAITSE
          - gs1:PackagingMarkedLabelAccreditationCode-TUNNUSTATUD_MAITSE
          - gs1:PackagingMarkedLabelAccreditationCode-UNIQUELY_FINNISH
          - gs1:PackagingMarkedLabelAccreditationCode-USDA
          - gs1:PackagingMarkedLabelAccreditationCode-UTZ_CERTIFIED
          - gs1:PackagingMarkedLabelAccreditationCode-VAELG_FULDKORN_FORST
          - gs1:PackagingMarkedLabelAccreditationCode-WWF_PANDA_LABEL
          description: 'GS1 code list PackagingMarkedLabelAccreditationCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: A marking that the product received recognition, endorsement, certification by following guidelines by the label issuing agency. This does not represent claims for regulatory purposes on products such as free from markings. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/packagingMarkedLabelAccreditation
    pantothenicAcidPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Pantothenic Acid per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/pantothenicAcidPerNutrientBasis
    phosphorusPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Phosphorus per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/phosphorusPerNutrientBasis
    polyolsPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Polyols per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/polyolsPerNutrientBasis
    polyunsaturatedFatPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Polyunsaturated fat per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/polyunsaturatedFatPerNutrientBasis
    potassiumPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Potassium per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/potassiumPerNutrientBasis
    preparationInformation:
      anyOf:
      - convenienceLevelPercent:
          type: number
          description: An indication of the ease of preparation for semi-prepared products. The convenience level indicates the level of preparation in percentage required to prepare and helps the consumer to assess how long it will take to prepare the meal.
        manufacturerPreparationCode:
          anyOf:
          - type: string
            enum:
            - gs1:PreparationTypeCode-AS_DRAINED
            - gs1:PreparationTypeCode-BAKE
            - gs1:PreparationTypeCode-BARBECUE
            - gs1:PreparationTypeCode-BLANCH
            - gs1:PreparationTypeCode-BLIND_BAKE
            - gs1:PreparationTypeCode-BOIL
            - gs1:PreparationTypeCode-BRAISE
            - gs1:PreparationTypeCode-BROIL
            - gs1:PreparationTypeCode-DEEP_FRY
            - gs1:PreparationTypeCode-DOUBLE_STEAM
            - gs1:PreparationTypeCode-FREEZE
            - gs1:PreparationTypeCode-FRY
            - gs1:PreparationTypeCode-GRIDDLE_FRY
            - gs1:PreparationTypeCode-GRILL
            - gs1:PreparationTypeCode-HEAT_AND_SERVE
            - gs1:PreparationTypeCode-MICROWAVE
            - gs1:PreparationTypeCode-PAN_FRY
            - gs1:PreparationTypeCode-POACH
            - gs1:PreparationTypeCode-PREPARED
            - gs1:PreparationTypeCode-PRESSURE_COOK
            - gs1:PreparationTypeCode-PRESSURE_FRY
            - gs1:PreparationTypeCode-READY_TO_DRINK
            - gs1:PreparationTypeCode-READY_TO_EAT
            - gs1:PreparationTypeCode-RECONSTITUTE
            - gs1:PreparationTypeCode-REFRIGERATE
            - gs1:PreparationTypeCode-ROAST
            - gs1:PreparationTypeCode-ROTISSERIE
            - gs1:PreparationTypeCode-SAUTE
            - gs1:PreparationTypeCode-SEAR
            - gs1:PreparationTypeCode-SIMMER
            - gs1:PreparationTypeCode-SMOKE
            - gs1:PreparationTypeCode-STEAM
            - gs1:PreparationTypeCode-STEW
            - gs1:PreparationTypeCode-STIR_FRY
            - gs1:PreparationTypeCode-THAW
            - gs1:PreparationTypeCode-UNPREPARED
            - gs1:PreparationTypeCode-UNSPECIFIED
            description: 'GS1 code list PreparationTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:PreparationTypeCode-AS_DRAINED
              - gs1:PreparationTypeCode-BAKE
              - gs1:PreparationTypeCode-BARBECUE
              - gs1:PreparationTypeCode-BLANCH
              - gs1:PreparationTypeCode-BLIND_BAKE
              - gs1:PreparationTypeCode-BOIL
              - gs1:PreparationTypeCode-BRAISE
              - gs1:PreparationTypeCode-BROIL
              - gs1:PreparationTypeCode-DEEP_FRY
              - gs1:PreparationTypeCode-DOUBLE_STEAM
              - gs1:PreparationTypeCode-FREEZE
              - gs1:PreparationTypeCode-FRY
              - gs1:PreparationTypeCode-GRIDDLE_FRY
              - gs1:PreparationTypeCode-GRILL
              - gs1:PreparationTypeCode-HEAT_AND_SERVE
              - gs1:PreparationTypeCode-MICROWAVE
              - gs1:PreparationTypeCode-PAN_FRY
              - gs1:PreparationTypeCode-POACH
              - gs1:PreparationTypeCode-PREPARED
              - gs1:PreparationTypeCode-PRESSURE_COOK
              - gs1:PreparationTypeCode-PRESSURE_FRY
              - gs1:PreparationTypeCode-READY_TO_DRINK
              - gs1:PreparationTypeCode-READY_TO_EAT
              - gs1:PreparationTypeCode-RECONSTITUTE
              - gs1:PreparationTypeCode-REFRIGERATE
              - gs1:PreparationTypeCode-ROAST
              - gs1:PreparationTypeCode-ROTISSERIE
              - gs1:PreparationTypeCode-SAUTE
              - gs1:PreparationTypeCode-SEAR
              - gs1:PreparationTypeCode-SIMMER
              - gs1:PreparationTypeCode-SMOKE
              - gs1:PreparationTypeCode-STEAM
              - gs1:PreparationTypeCode-STEW
              - gs1:PreparationTypeCode-STIR_FRY
              - gs1:PreparationTypeCode-THAW
              - gs1:PreparationTypeCode-UNPREPARED
              - gs1:PreparationTypeCode-UNSPECIFIED
              description: 'GS1 code list PreparationTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: Code indicating the preparation methods that a manufacturer has used in the manufacturing of a product for example DEEP_FRY.
        maximumOptimumConsumptionTemperature:
          anyOf:
          - type: object
            description: GS1 QuantitativeValue.
            properties:
              unitCode:
                type: string
                description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
              value:
                type: number
                description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          - type: array
            items:
              type: object
              description: GS1 QuantitativeValue.
              properties:
                unitCode:
                  type: string
                  description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                value:
                  type: number
                  description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          description: The upper limit drinking temperature of the optimum range of the drinking temperature. The optimum range of the drinking temperature is a recommendation and is based on the experience of the individual producer. Allows for the representation of the same value in different units of measure but not multiple values.
        minimumOptimumConsumptionTemperature:
          anyOf:
          - type: object
            description: GS1 QuantitativeValue.
            properties:
              unitCode:
                type: string
                description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
              value:
                type: number
                description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          - type: array
            items:
              type: object
              description: GS1 QuantitativeValue.
              properties:
                unitCode:
                  type: string
                  description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                value:
                  type: number
                  description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          description: The lower limit drinking temperature of the optimum range of the drinking temperature. The optimum range of the drinking temperature is a recommendation and is based on the experience of the individual producer. Allows for the representation of the same value in different units of measure but not multiple values.
        preparationCode:
          anyOf:
          - type: string
            enum:
            - gs1:PreparationTypeCode-AS_DRAINED
            - gs1:PreparationTypeCode-BAKE
            - gs1:PreparationTypeCode-BARBECUE
            - gs1:PreparationTypeCode-BLANCH
            - gs1:PreparationTypeCode-BLIND_BAKE
            - gs1:PreparationTypeCode-BOIL
            - gs1:PreparationTypeCode-BRAISE
            - gs1:PreparationTypeCode-BROIL
            - gs1:PreparationTypeCode-DEEP_FRY
            - gs1:PreparationTypeCode-DOUBLE_STEAM
            - gs1:PreparationTypeCode-FREEZE
            - gs1:PreparationTypeCode-FRY
            - gs1:PreparationTypeCode-GRIDDLE_FRY
            - gs1:PreparationTypeCode-GRILL
            - gs1:PreparationTypeCode-HEAT_AND_SERVE
            - gs1:PreparationTypeCode-MICROWAVE
            - gs1:PreparationTypeCode-PAN_FRY
            - gs1:PreparationTypeCode-POACH
            - gs1:PreparationTypeCode-PREPARED
            - gs1:PreparationTypeCode-PRESSURE_COOK
            - gs1:PreparationTypeCode-PRESSURE_FRY
            - gs1:PreparationTypeCode-READY_TO_DRINK
            - gs1:PreparationTypeCode-READY_TO_EAT
            - gs1:PreparationTypeCode-RECONSTITUTE
            - gs1:PreparationTypeCode-REFRIGERATE
            - gs1:PreparationTypeCode-ROAST
            - gs1:PreparationTypeCode-ROTISSERIE
            - gs1:PreparationTypeCode-SAUTE
            - gs1:PreparationTypeCode-SEAR
            - gs1:PreparationTypeCode-SIMMER
            - gs1:PreparationTypeCode-SMOKE
            - gs1:PreparationTypeCode-STEAM
            - gs1:PreparationTypeCode-STEW
            - gs1:PreparationTypeCode-STIR_FRY
            - gs1:PreparationTypeCode-THAW
            - gs1:PreparationTypeCode-UNPREPARED
            - gs1:PreparationTypeCode-UNSPECIFIED
            description: 'GS1 code list PreparationTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:PreparationTypeCode-AS_DRAINED
              - gs1:PreparationTypeCode-BAKE
              - gs1:PreparationTypeCode-BARBECUE
              - gs1:PreparationTypeCode-BLANCH
              - gs1:PreparationTypeCode-BLIND_BAKE
              - gs1:PreparationTypeCode-BOIL
              - gs1:PreparationTypeCode-BRAISE
              - gs1:PreparationTypeCode-BROIL
              - gs1:PreparationTypeCode-DEEP_FRY
              - gs1:PreparationTypeCode-DOUBLE_STEAM
              - gs1:PreparationTypeCode-FREEZE
              - gs1:PreparationTypeCode-FRY
              - gs1:PreparationTypeCode-GRIDDLE_FRY
              - gs1:PreparationTypeCode-GRILL
              - gs1:PreparationTypeCode-HEAT_AND_SERVE
              - gs1:PreparationTypeCode-MICROWAVE
              - gs1:PreparationTypeCode-PAN_FRY
              - gs1:PreparationTypeCode-POACH
              - gs1:PreparationTypeCode-PREPARED
              - gs1:PreparationTypeCode-PRESSURE_COOK
              - gs1:PreparationTypeCode-PRESSURE_FRY
              - gs1:PreparationTypeCode-READY_TO_DRINK
              - gs1:PreparationTypeCode-READY_TO_EAT
              - gs1:PreparationTypeCode-RECONSTITUTE
              - gs1:PreparationTypeCode-REFRIGERATE
              - gs1:PreparationTypeCode-ROAST
              - gs1:PreparationTypeCode-ROTISSERIE
              - gs1:PreparationTypeCode-SAUTE
              - gs1:PreparationTypeCode-SEAR
              - gs1:PreparationTypeCode-SIMMER
              - gs1:PreparationTypeCode-SMOKE
              - gs1:PreparationTypeCode-STEAM
              - gs1:PreparationTypeCode-STEW
              - gs1:PreparationTypeCode-STIR_FRY
              - gs1:PreparationTypeCode-THAW
              - gs1:PreparationTypeCode-UNPREPARED
              - gs1:PreparationTypeCode-UNSPECIFIED
              description: 'GS1 code list PreparationTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: Code specifying the preparation state of the product for which the nutrient information is valid. PREPARED, UNPREPARED.
        preparationConsumptionPrecautions:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: Specifies additional precautions to be taken before preparation or consumption of the product.
        preparationInstructions:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: Free text providing instructions on how to prepare the product before serving.
        yield:
          anyOf:
          - type: object
            description: GS1 ProductYieldDetails.
            properties:
              productYield:
                anyOf:
                - type: object
                  description: GS1 QuantitativeValue.
                  properties:
                    unitCode:
                      type: string
                      description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                    value:
                      type: number
                      description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
                - type: array
                  items:
                    type: object
                    description: GS1 QuantitativeValue.
                    properties:
                      unitCode:
                        type: string
                        description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                      value:
                        type: number
                        description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
                description: Product quantity after preparation. This can differ based on productYieldType
              productYieldType:
                anyOf:
                - type: string
                  enum:
                  - gs1:ProductYieldTypeCode-AFTER_COOKING
                  - gs1:ProductYieldTypeCode-AFTER_DILUTION
                  - gs1:ProductYieldTypeCode-DRAINED_WEIGHT
                  - gs1:ProductYieldTypeCode-UNSPECIFIED
                  description: 'GS1 code list ProductYieldTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
                - type: array
                  items:
                    type: string
                    enum:
                    - gs1:ProductYieldTypeCode-AFTER_COOKING
                    - gs1:ProductYieldTypeCode-AFTER_DILUTION
                    - gs1:ProductYieldTypeCode-DRAINED_WEIGHT
                    - gs1:ProductYieldTypeCode-UNSPECIFIED
                    description: 'GS1 code list ProductYieldTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
                description: 'Code indicating the type of yield measurement specified in productYield. Examples: AFTER_DILUTION, DRAINED_WEIGHT.'
              productYieldVariationPercentage:
                type: number
                description: Indication of range in percent of the given cooking / roasting loss. Percentage that the actual weight of the product differs upward or downward from the average or estimated product yield.
          - type: array
            items:
              type: object
              description: GS1 ProductYieldDetails.
              properties:
                productYield:
                  anyOf:
                  - type: object
                    description: GS1 QuantitativeValue.
                    properties:
                      unitCode:
                        type: string
                        description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                      value:
                        type: number
                        description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
                  - type: array
                    items: {}
                  description: Product quantity after preparation. This can differ based on productYieldType
                productYieldType:
                  anyOf:
                  - type: string
                    enum:
                    - gs1:ProductYieldTypeCode-AFTER_COOKING
                    - gs1:ProductYieldTypeCode-AFTER_DILUTION
                    - gs1:ProductYieldTypeCode-DRAINED_WEIGHT
                    - gs1:ProductYieldTypeCode-UNSPECIFIED
                    description: 'GS1 code list ProductYieldTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
                  - type: array
                    items: {}
                  description: 'Code indicating the type of yield measurement specified in productYield. Examples: AFTER_DILUTION, DRAINED_WEIGHT.'
                productYieldVariationPercentage:
                  type: number
                  description: Indication of range in percent of the given cooking / roasting loss. Percentage that the actual weight of the product differs upward or downward from the average or estimated product yield.
          description: Product quantity after preparation.
      - type: array
        items:
          type: object
          description: GS1 FoodAndBeveragePreparationInformation.
          properties:
            convenienceLevelPercent:
              type: number
              description: An indication of the ease of preparation for semi-prepared products. The convenience level indicates the level of preparation in percentage required to prepare and helps the consumer to assess how long it will take to prepare the meal.
            manufacturerPreparationCode:
              anyOf:
              - type: string
                enum:
                - gs1:PreparationTypeCode-AS_DRAINED
                - gs1:PreparationTypeCode-BAKE
                - gs1:PreparationTypeCode-BARBECUE
                - gs1:PreparationTypeCode-BLANCH
                - gs1:PreparationTypeCode-BLIND_BAKE
                - gs1:PreparationTypeCode-BOIL
                - gs1:PreparationTypeCode-BRAISE
                - gs1:PreparationTypeCode-BROIL
                - gs1:PreparationTypeCode-DEEP_FRY
                - gs1:PreparationTypeCode-DOUBLE_STEAM
                - gs1:PreparationTypeCode-FREEZE
                - gs1:PreparationTypeCode-FRY
                - gs1:PreparationTypeCode-GRIDDLE_FRY
                - gs1:PreparationTypeCode-GRILL
                - gs1:PreparationTypeCode-HEAT_AND_SERVE
                - gs1:PreparationTypeCode-MICROWAVE
                - gs1:PreparationTypeCode-PAN_FRY
                - gs1:PreparationTypeCode-POACH
                - gs1:PreparationTypeCode-PREPARED
                - gs1:PreparationTypeCode-PRESSURE_COOK
                - gs1:PreparationTypeCode-PRESSURE_FRY
                - gs1:PreparationTypeCode-READY_TO_DRINK
                - gs1:PreparationTypeCode-READY_TO_EAT
                - gs1:PreparationTypeCode-RECONSTITUTE
                - gs1:PreparationTypeCode-REFRIGERATE
                - gs1:PreparationTypeCode-ROAST
                - gs1:PreparationTypeCode-ROTISSERIE
                - gs1:PreparationTypeCode-SAUTE
                - gs1:PreparationTypeCode-SEAR
                - gs1:PreparationTypeCode-SIMMER
                - gs1:PreparationTypeCode-SMOKE
                - gs1:PreparationTypeCode-STEAM
                - gs1:PreparationTypeCode-STEW
                - gs1:PreparationTypeCode-STIR_FRY
                - gs1:PreparationTypeCode-THAW
                - gs1:PreparationTypeCode-UNPREPARED
                - gs1:PreparationTypeCode-UNSPECIFIED
                description: 'GS1 code list PreparationTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:PreparationTypeCode-AS_DRAINED
                  - gs1:PreparationTypeCode-BAKE
                  - gs1:PreparationTypeCode-BARBECUE
                  - gs1:PreparationTypeCode-BLANCH
                  - gs1:PreparationTypeCode-BLIND_BAKE
                  - gs1:PreparationTypeCode-BOIL
                  - gs1:PreparationTypeCode-BRAISE
                  - gs1:PreparationTypeCode-BROIL
                  - gs1:PreparationTypeCode-DEEP_FRY
                  - gs1:PreparationTypeCode-DOUBLE_STEAM
                  - gs1:PreparationTypeCode-FREEZE
                  - gs1:PreparationTypeCode-FRY
                  - gs1:PreparationTypeCode-GRIDDLE_FRY
                  - gs1:PreparationTypeCode-GRILL
                  - gs1:PreparationTypeCode-HEAT_AND_SERVE
                  - gs1:PreparationTypeCode-MICROWAVE
                  - gs1:PreparationTypeCode-PAN_FRY
                  - gs1:PreparationTypeCode-POACH
                  - gs1:PreparationTypeCode-PREPARED
                  - gs1:PreparationTypeCode-PRESSURE_COOK
                  - gs1:PreparationTypeCode-PRESSURE_FRY
                  - gs1:PreparationTypeCode-READY_TO_DRINK
                  - gs1:PreparationTypeCode-READY_TO_EAT
                  - gs1:PreparationTypeCode-RECONSTITUTE
                  - gs1:PreparationTypeCode-REFRIGERATE
                  - gs1:PreparationTypeCode-ROAST
                  - gs1:PreparationTypeCode-ROTISSERIE
                  - gs1:PreparationTypeCode-SAUTE
                  - gs1:PreparationTypeCode-SEAR
                  - gs1:PreparationTypeCode-SIMMER
                  - gs1:PreparationTypeCode-SMOKE
                  - gs1:PreparationTypeCode-STEAM
                  - gs1:PreparationTypeCode-STEW
                  - gs1:PreparationTypeCode-STIR_FRY
                  - gs1:PreparationTypeCode-THAW
                  - gs1:PreparationTypeCode-UNPREPARED
                  - gs1:PreparationTypeCode-UNSPECIFIED
                  description: 'GS1 code list PreparationTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: Code indicating the preparation methods that a manufacturer has used in the manufacturing of a product for example DEEP_FRY.
            maximumOptimumConsumptionTemperature:
              anyOf:
              - type: object
                description: GS1 QuantitativeValue.
                properties:
                  unitCode:
                    type: string
                    description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                  value:
                    type: number
                    description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              - type: array
                items:
                  type: object
                  description: GS1 QuantitativeValue.
                  properties:
                    unitCode:
                      type: string
                      description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                    value:
                      type: number
                      description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              description: The upper limit drinking temperature of the optimum range of the drinking temperature. The optimum range of the drinking temperature is a recommendation and is based on the experience of the individual producer. Allows for the representation of the same value in different units of measure but not multiple values.
            minimumOptimumConsumptionTemperature:
              anyOf:
              - type: object
                description: GS1 QuantitativeValue.
                properties:
                  unitCode:
                    type: string
                    description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                  value:
                    type: number
                    description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              - type: array
                items:
                  type: object
                  description: GS1 QuantitativeValue.
                  properties:
                    unitCode:
                      type: string
                      description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                    value:
                      type: number
                      description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              description: The lower limit drinking temperature of the optimum range of the drinking temperature. The optimum range of the drinking temperature is a recommendation and is based on the experience of the individual producer. Allows for the representation of the same value in different units of measure but not multiple values.
            preparationCode:
              anyOf:
              - type: string
                enum:
                - gs1:PreparationTypeCode-AS_DRAINED
                - gs1:PreparationTypeCode-BAKE
                - gs1:PreparationTypeCode-BARBECUE
                - gs1:PreparationTypeCode-BLANCH
                - gs1:PreparationTypeCode-BLIND_BAKE
                - gs1:PreparationTypeCode-BOIL
                - gs1:PreparationTypeCode-BRAISE
                - gs1:PreparationTypeCode-BROIL
                - gs1:PreparationTypeCode-DEEP_FRY
                - gs1:PreparationTypeCode-DOUBLE_STEAM
                - gs1:PreparationTypeCode-FREEZE
                - gs1:PreparationTypeCode-FRY
                - gs1:PreparationTypeCode-GRIDDLE_FRY
                - gs1:PreparationTypeCode-GRILL
                - gs1:PreparationTypeCode-HEAT_AND_SERVE
                - gs1:PreparationTypeCode-MICROWAVE
                - gs1:PreparationTypeCode-PAN_FRY
                - gs1:PreparationTypeCode-POACH
                - gs1:PreparationTypeCode-PREPARED
                - gs1:PreparationTypeCode-PRESSURE_COOK
                - gs1:PreparationTypeCode-PRESSURE_FRY
                - gs1:PreparationTypeCode-READY_TO_DRINK
                - gs1:PreparationTypeCode-READY_TO_EAT
                - gs1:PreparationTypeCode-RECONSTITUTE
                - gs1:PreparationTypeCode-REFRIGERATE
                - gs1:PreparationTypeCode-ROAST
                - gs1:PreparationTypeCode-ROTISSERIE
                - gs1:PreparationTypeCode-SAUTE
                - gs1:PreparationTypeCode-SEAR
                - gs1:PreparationTypeCode-SIMMER
                - gs1:PreparationTypeCode-SMOKE
                - gs1:PreparationTypeCode-STEAM
                - gs1:PreparationTypeCode-STEW
                - gs1:PreparationTypeCode-STIR_FRY
                - gs1:PreparationTypeCode-THAW
                - gs1:PreparationTypeCode-UNPREPARED
                - gs1:PreparationTypeCode-UNSPECIFIED
                description: 'GS1 code list PreparationTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:PreparationTypeCode-AS_DRAINED
                  - gs1:PreparationTypeCode-BAKE
                  - gs1:PreparationTypeCode-BARBECUE
                  - gs1:PreparationTypeCode-BLANCH
                  - gs1:PreparationTypeCode-BLIND_BAKE
                  - gs1:PreparationTypeCode-BOIL
                  - gs1:PreparationTypeCode-BRAISE
                  - gs1:PreparationTypeCode-BROIL
                  - gs1:PreparationTypeCode-DEEP_FRY
                  - gs1:PreparationTypeCode-DOUBLE_STEAM
                  - gs1:PreparationTypeCode-FREEZE
                  - gs1:PreparationTypeCode-FRY
                  - gs1:PreparationTypeCode-GRIDDLE_FRY
                  - gs1:PreparationTypeCode-GRILL
                  - gs1:PreparationTypeCode-HEAT_AND_SERVE
                  - gs1:PreparationTypeCode-MICROWAVE
                  - gs1:PreparationTypeCode-PAN_FRY
                  - gs1:PreparationTypeCode-POACH
                  - gs1:PreparationTypeCode-PREPARED
                  - gs1:PreparationTypeCode-PRESSURE_COOK
                  - gs1:PreparationTypeCode-PRESSURE_FRY
                  - gs1:PreparationTypeCode-READY_TO_DRINK
                  - gs1:PreparationTypeCode-READY_TO_EAT
                  - gs1:PreparationTypeCode-RECONSTITUTE
                  - gs1:PreparationTypeCode-REFRIGERATE
                  - gs1:PreparationTypeCode-ROAST
                  - gs1:PreparationTypeCode-ROTISSERIE
                  - gs1:PreparationTypeCode-SAUTE
                  - gs1:PreparationTypeCode-SEAR
                  - gs1:PreparationTypeCode-SIMMER
                  - gs1:PreparationTypeCode-SMOKE
                  - gs1:PreparationTypeCode-STEAM
                  - gs1:PreparationTypeCode-STEW
                  - gs1:PreparationTypeCode-STIR_FRY
                  - gs1:PreparationTypeCode-THAW
                  - gs1:PreparationTypeCode-UNPREPARED
                  - gs1:PreparationTypeCode-UNSPECIFIED
                  description: 'GS1 code list PreparationTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: Code specifying the preparation state of the product for which the nutrient information is valid. PREPARED, UNPREPARED.
            preparationConsumptionPrecautions:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: Specifies additional precautions to be taken before preparation or consumption of the product.
            preparationInstructions:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: Free text providing instructions on how to prepare the product before serving.
            yield:
              anyOf:
              - type: object
                description: GS1 ProductYieldDetails.
                properties:
                  productYield:
                    anyOf:
                    - type: object
                      description: GS1 QuantitativeValue.
                      properties:
                        unitCode:
                          type: string
                          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                        value:
                          type: number
                          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
                    - type: array
                      items: {}
                    description: Product quantity after preparation. This can differ based on productYieldType
                  productYieldType:
                    anyOf:
                    - type: string
                      enum:
                      - gs1:ProductYieldTypeCode-AFTER_COOKING
                      - gs1:ProductYieldTypeCode-AFTER_DILUTION
                      - gs1:ProductYieldTypeCode-DRAINED_WEIGHT
                      - gs1:ProductYieldTypeCode-UNSPECIFIED
                      description: 'GS1 code list ProductYieldTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
                    - type: array
                      items: {}
                    description: 'Code indicating the type of yield measurement specified in productYield. Examples: AFTER_DILUTION, DRAINED_WEIGHT.'
                  productYieldVariationPercentage:
                    type: number
                    description: Indication of range in percent of the given cooking / roasting loss. Percentage that the actual weight of the product differs upward or downward from the average or estimated product yield.
              - type: array
                items:
                  type: object
                  description: GS1 ProductYieldDetails.
                  properties:
                    productYield:
                      anyOf:
                      - {}
                      - {}
                      description: Product quantity after preparation. This can differ based on productYieldType
                    productYieldType:
                      anyOf:
                      - {}
                      - {}
                      description: 'Code indicating the type of yield measurement specified in productYield. Examples: AFTER_DILUTION, DRAINED_WEIGHT.'
                    productYieldVariationPercentage:
                      type: number
                      description: Indication of range in percent of the given cooking / roasting loss. Percentage that the actual weight of the product differs upward or downward from the average or estimated product yield.
              description: Product quantity after preparation.
      description: Links to information about how to prepare a specific Food/Beverage/Tobacco product.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/preparationInformation
    preservationTechnique:
      anyOf:
      - type: string
        enum:
        - gs1:PreservationTechniqueCode-ACIDIFICATION
        - gs1:PreservationTechniqueCode-ALCOHOL_CURING
        - gs1:PreservationTechniqueCode-ATTESTED_MILK
        - gs1:PreservationTechniqueCode-BOILING
        - gs1:PreservationTechniqueCode-BRINING
        - gs1:PreservationTechniqueCode-CANNING
        - gs1:PreservationTechniqueCode-COLD_SMOKE_CURING
        - gs1:PreservationTechniqueCode-CONSERVE
        - gs1:PreservationTechniqueCode-DEHYDRATION
        - gs1:PreservationTechniqueCode-DRYING
        - gs1:PreservationTechniqueCode-FERMENTATION
        - gs1:PreservationTechniqueCode-FREEZE_DRYING
        - gs1:PreservationTechniqueCode-FREEZING
        - gs1:PreservationTechniqueCode-HIGH_TEMPERATURE_TREATED_MILK
        - gs1:PreservationTechniqueCode-HOT_SMOKE_CURING
        - gs1:PreservationTechniqueCode-IONISATION
        - gs1:PreservationTechniqueCode-IRRADIATION
        - gs1:PreservationTechniqueCode-PASTEURISATION
        - gs1:PreservationTechniqueCode-QUICK_FREEZING
        - gs1:PreservationTechniqueCode-SALT_CURING
        - gs1:PreservationTechniqueCode-SOUS_VIDE
        - gs1:PreservationTechniqueCode-STERILISATION
        - gs1:PreservationTechniqueCode-SUGAR_CURING
        - gs1:PreservationTechniqueCode-ULTRA_HIGH_TEMPERATURE
        - gs1:PreservationTechniqueCode-UNDER_MODIFIED_ATMOSPHERE
        - gs1:PreservationTechniqueCode-VACUUM_PACKED
        description: 'GS1 code list PreservationTechniqueCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:PreservationTechniqueCode-ACIDIFICATION
          - gs1:PreservationTechniqueCode-ALCOHOL_CURING
          - gs1:PreservationTechniqueCode-ATTESTED_MILK
          - gs1:PreservationTechniqueCode-BOILING
          - gs1:PreservationTechniqueCode-BRINING
          - gs1:PreservationTechniqueCode-CANNING
          - gs1:PreservationTechniqueCode-COLD_SMOKE_CURING
          - gs1:PreservationTechniqueCode-CONSERVE
          - gs1:PreservationTechniqueCode-DEHYDRATION
          - gs1:PreservationTechniqueCode-DRYING
          - gs1:PreservationTechniqueCode-FERMENTATION
          - gs1:PreservationTechniqueCode-FREEZE_DRYING
          - gs1:PreservationTechniqueCode-FREEZING
          - gs1:PreservationTechniqueCode-HIGH_TEMPERATURE_TREATED_MILK
          - gs1:PreservationTechniqueCode-HOT_SMOKE_CURING
          - gs1:PreservationTechniqueCode-IONISATION
          - gs1:PreservationTechniqueCode-IRRADIATION
          - gs1:PreservationTechniqueCode-PASTEURISATION
          - gs1:PreservationTechniqueCode-QUICK_FREEZING
          - gs1:PreservationTechniqueCode-SALT_CURING
          - gs1:PreservationTechniqueCode-SOUS_VIDE
          - gs1:PreservationTechniqueCode-STERILISATION
          - gs1:PreservationTechniqueCode-SUGAR_CURING
          - gs1:PreservationTechniqueCode-ULTRA_HIGH_TEMPERATURE
          - gs1:PreservationTechniqueCode-UNDER_MODIFIED_ATMOSPHERE
          - gs1:PreservationTechniqueCode-VACUUM_PACKED
          description: 'GS1 code list PreservationTechniqueCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Code indicating the preservation technique used to preserve the product from deterioration, for example, BRINING. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/preservationTechnique
    primaryAlternateProduct:
      anyOf:
      - type: string
        format: uri
      - type: array
        items:
          type: string
          format: uri
      description: A product that is similar to the current product but is not exact match. Same form fit function, e.g. same product different colour, different package size, better quality. Points to Product entities.
      x-ngsi:
        type: Relationship
        model: https://ref.gs1.org/voc/primaryAlternateProduct
    productDescription:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: 'An understandable and useable description of a product using brand and other descriptors. This attribute is filled with as little abbreviation as possible, while keeping to a reasonable length. This should be a meaningful description of the product with full spelling to facilitate message processing. Retailers can use this description as the base to fully understand the brand, flavour, scent etc. of the specific product, in order to accurately create a product description as needed for their internal systems. Examples: XYZ Brand Base Invisible Solid Deodorant AP Stick Spring Breeze.'
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/productDescription
    productFeatureBenefit:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Element for consumer facing marketing content to describe the key features or benefits of the style suitable for display purposes.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/productFeatureBenefit
    productFormDescription:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: The physical form or shape of the product. Used, for example, in pharmaceutical industry to indicate the formulation of the product. Defines the form the product takes and is distinct from the form of the packaging.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/productFormDescription
    productID:
      type: string
      description: Additional means to the Global Trade Item Number to identify a product.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/productID
    productionDate:
      type: string
      format: date
      description: The production date is the production or assembly date determined by the manufacturer. The date may refer to the trade item itself or to items contained.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/productionDate
    productionDateTime:
      type: string
      format: date-time
      description: The date and time of production (or assembly). The date and time of production is determined by the manufacturer. The date and time may refer to the trade item itself or to the items contained.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/productionDateTime
    productionVariantDescription:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: 'Free text assigned by the manufacturer to describe the production variant. Examples are: package series X, package series Y.'
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/productionVariantDescription
    productionVariantEffectiveDateTime:
      type: string
      format: date-time
      description: The start date of a production variant. The variant applies to products having a date mark (a best before date or expiration date) on the package that comes on or after the effective date.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/productionVariantEffectiveDateTime
    productMarketingMessage:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Marketing message associated with the product. Consumer-friendly marketing detailed description of the product.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/productMarketingMessage
    productName:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Consumer friendly short description of the product suitable for compact presentation.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/productName
    productRange:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: A name, used by a Brand Owner, that span multiple consumer categories or uses. E.g. (Waist Watchers).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/productRange
    productSustainabilityInfo:
      type: string
      format: uri
      description: This term has been deprecated. Please use gs1:sustainabilityInfo instead.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/productSustainabilityInfo
    proteinPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Protein per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/proteinPerNutrientBasis
    provenanceStatement:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: 'Free text description of the region or place the product originates from. This is to be specifically used to specify areas such as cities, mountain ranges, regions. Examples: Made in the Thuringen Mountains, Made in Paris, From the Napa Valley.'
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/provenanceStatement
    referencedFile:
      anyOf:
      - fileLanguageCode:
          type: string
          description: The specified language to which the digital asset is targeted. It is recommended to use the ISO 639-1 language code.
        filePixelHeight:
          type: integer
          description: The number of pixels along the vertical axis of the image.
        filePixelWidth:
          type: integer
          description: The number of pixels along the horizontal axis of the image.
        referencedFileEffectiveEndDateTime:
          type: string
          format: date-time
          description: The date upon which the target of this external link ceases to be effective for use.
        referencedFileEffectiveStartDateTime:
          type: string
          format: date-time
          description: The date upon which the target of this external link begins to be effective for use.
        referencedFileSize:
          anyOf:
          - type: object
            description: GS1 QuantitativeValue.
            properties:
              unitCode:
                type: string
                description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
              value:
                type: number
                description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          - type: array
            items:
              type: object
              description: GS1 QuantitativeValue.
              properties:
                unitCode:
                  type: string
                  description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                value:
                  type: number
                  description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
          description: The size of the file as it is stored in an uncompressed format.
        referencedFileType:
          anyOf:
          - type: string
            enum:
            - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
            - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
            - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
            - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-AUDIO
            - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
            - gs1:ReferencedFileTypeCode-BARCODE
            - gs1:ReferencedFileTypeCode-CERTIFICATION
            - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
            - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
            - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
            - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
            - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
            - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
            - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
            - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
            - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
            - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-DOCUMENT
            - gs1:ReferencedFileTypeCode-DOP_SHEET
            - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
            - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
            - gs1:ReferencedFileTypeCode-ENERGY_LABEL
            - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
            - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
            - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
            - gs1:ReferencedFileTypeCode-IFU
            - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
            - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
            - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
            - gs1:ReferencedFileTypeCode-LOGO
            - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
            - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
            - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
            - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
            - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
            - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
            - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
            - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
            - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
            - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
            - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
            - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
            - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
            - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-PLANOGRAM
            - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
            - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
            - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
            - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
            - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
            - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
            - gs1:ReferencedFileTypeCode-QR_CODE
            - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
            - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
            - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
            - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
            - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
            - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
            - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
            - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
            - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
            - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
            - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
            - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
            - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
            - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
            - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
            - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
            - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
            - gs1:ReferencedFileTypeCode-VIDEO
            - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
            - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
            - gs1:ReferencedFileTypeCode-WEBSITE
            - gs1:ReferencedFileTypeCode-ZOOM_VIEW
            description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
              - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
              - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
              - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-AUDIO
              - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
              - gs1:ReferencedFileTypeCode-BARCODE
              - gs1:ReferencedFileTypeCode-CERTIFICATION
              - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
              - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
              - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
              - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
              - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
              - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
              - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
              - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
              - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
              - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-DOCUMENT
              - gs1:ReferencedFileTypeCode-DOP_SHEET
              - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
              - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
              - gs1:ReferencedFileTypeCode-ENERGY_LABEL
              - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
              - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
              - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
              - gs1:ReferencedFileTypeCode-IFU
              - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
              - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
              - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
              - gs1:ReferencedFileTypeCode-LOGO
              - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
              - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
              - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
              - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
              - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
              - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
              - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
              - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
              - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
              - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
              - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
              - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
              - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
              - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-PLANOGRAM
              - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
              - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
              - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
              - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
              - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
              - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
              - gs1:ReferencedFileTypeCode-QR_CODE
              - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
              - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
              - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
              - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
              - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
              - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
              - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
              - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
              - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
              - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
              - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
              - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
              - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
              - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
              - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
              - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
              - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
              - gs1:ReferencedFileTypeCode-VIDEO
              - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
              - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
              - gs1:ReferencedFileTypeCode-WEBSITE
              - gs1:ReferencedFileTypeCode-ZOOM_VIEW
              description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: A code indicating the purpose or role of file (not a MIME type) that is being referenced, for example PRODUCT_LABEL_IMAGE. This code is used when the purpose of a file is not specified in the property.
        referencedFileURL:
          type: string
          format: uri
          description: Simple text string that refers to a resource on the internet, URLs may refer to documents, resources, people, etc.
      - type: array
        items:
          type: object
          description: GS1 ReferencedFileDetails.
          properties:
            fileLanguageCode:
              type: string
              description: The specified language to which the digital asset is targeted. It is recommended to use the ISO 639-1 language code.
            filePixelHeight:
              type: integer
              description: The number of pixels along the vertical axis of the image.
            filePixelWidth:
              type: integer
              description: The number of pixels along the horizontal axis of the image.
            referencedFileEffectiveEndDateTime:
              type: string
              format: date-time
              description: The date upon which the target of this external link ceases to be effective for use.
            referencedFileEffectiveStartDateTime:
              type: string
              format: date-time
              description: The date upon which the target of this external link begins to be effective for use.
            referencedFileSize:
              anyOf:
              - type: object
                description: GS1 QuantitativeValue.
                properties:
                  unitCode:
                    type: string
                    description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                  value:
                    type: number
                    description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              - type: array
                items:
                  type: object
                  description: GS1 QuantitativeValue.
                  properties:
                    unitCode:
                      type: string
                      description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                    value:
                      type: number
                      description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
              description: The size of the file as it is stored in an uncompressed format.
            referencedFileType:
              anyOf:
              - type: string
                enum:
                - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
                - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
                - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
                - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-AUDIO
                - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
                - gs1:ReferencedFileTypeCode-BARCODE
                - gs1:ReferencedFileTypeCode-CERTIFICATION
                - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
                - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
                - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
                - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
                - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
                - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
                - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
                - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
                - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
                - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-DOCUMENT
                - gs1:ReferencedFileTypeCode-DOP_SHEET
                - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
                - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
                - gs1:ReferencedFileTypeCode-ENERGY_LABEL
                - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
                - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
                - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
                - gs1:ReferencedFileTypeCode-IFU
                - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
                - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
                - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
                - gs1:ReferencedFileTypeCode-LOGO
                - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
                - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
                - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
                - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
                - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
                - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
                - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
                - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
                - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
                - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
                - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
                - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
                - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
                - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-PLANOGRAM
                - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
                - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
                - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
                - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
                - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
                - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
                - gs1:ReferencedFileTypeCode-QR_CODE
                - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
                - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
                - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
                - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
                - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
                - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
                - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
                - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
                - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
                - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
                - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
                - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
                - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
                - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
                - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
                - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
                - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
                - gs1:ReferencedFileTypeCode-VIDEO
                - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
                - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
                - gs1:ReferencedFileTypeCode-WEBSITE
                - gs1:ReferencedFileTypeCode-ZOOM_VIEW
                description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:ReferencedFileTypeCode-360_DEGREE_IMAGE
                  - gs1:ReferencedFileTypeCode-AMBIENCE_MOOD_IMAGE
                  - gs1:ReferencedFileTypeCode-APPLICATION_IMAGE
                  - gs1:ReferencedFileTypeCode-ASSEMBLY_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-AUDIO
                  - gs1:ReferencedFileTypeCode-AWARD_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-BARCODE
                  - gs1:ReferencedFileTypeCode-CERTIFICATION
                  - gs1:ReferencedFileTypeCode-CHEMICAL_ASSESSMENT_SUMMARY
                  - gs1:ReferencedFileTypeCode-CHEMICAL_SAFETY_REPORT
                  - gs1:ReferencedFileTypeCode-CHILD_NUTRITION_LABEL
                  - gs1:ReferencedFileTypeCode-CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-CLINICIAN_MEDICINE_INFORMATION
                  - gs1:ReferencedFileTypeCode-CONSUMER_HANDLING_AND_STORAGE
                  - gs1:ReferencedFileTypeCode-CONTENT_TEXTURE_IMAGE
                  - gs1:ReferencedFileTypeCode-CROSSSECTION_VIEW
                  - gs1:ReferencedFileTypeCode-DECLARATION_OF_CONFORMITY
                  - gs1:ReferencedFileTypeCode-DIET_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-DISPOSAL_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-DOCUMENT
                  - gs1:ReferencedFileTypeCode-DOP_SHEET
                  - gs1:ReferencedFileTypeCode-DRUG_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-ECOLOGICAL_FACT_SHEET
                  - gs1:ReferencedFileTypeCode-ENERGY_LABEL
                  - gs1:ReferencedFileTypeCode-FOOD_CONTACT_CONFORMITY_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-GROUP_CHARACTERISTIC_SHEET
                  - gs1:ReferencedFileTypeCode-HAZARDOUS_SUBSTANCES_DATA
                  - gs1:ReferencedFileTypeCode-IFU
                  - gs1:ReferencedFileTypeCode-IFU_INCLUDING_CLEANING_DISINFECTION_STERILISATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-INGREDIENTS_LABEL
                  - gs1:ReferencedFileTypeCode-INTERNAL_VIEW
                  - gs1:ReferencedFileTypeCode-LIGHTING_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-LOGO
                  - gs1:ReferencedFileTypeCode-MARKETING_INFORMATION
                  - gs1:ReferencedFileTypeCode-MATERIAL_SAMPLES
                  - gs1:ReferencedFileTypeCode-MOBILE_DEVICE_IMAGE
                  - gs1:ReferencedFileTypeCode-MOBILE_READY_HERO_IMAGE
                  - gs1:ReferencedFileTypeCode-MONTAGE_IMAGE
                  - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-NUTRITION_FACT_LABEL_WITH_INGREDIENTS
                  - gs1:ReferencedFileTypeCode-OPTIMIZED_PACK_IMAGE
                  - gs1:ReferencedFileTypeCode-ORGANIC_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-OTHER_EXTERNAL_INFORMATION
                  - gs1:ReferencedFileTypeCode-OUT_OF_PACKAGE_IMAGE
                  - gs1:ReferencedFileTypeCode-PACKAGING_ARTWORK
                  - gs1:ReferencedFileTypeCode-PATIENT_INFORMATION_LEAFLET
                  - gs1:ReferencedFileTypeCode-PETFOOD_FEEDING_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-PLANOGRAM
                  - gs1:ReferencedFileTypeCode-PREPARATION_INSTRUCTIONS
                  - gs1:ReferencedFileTypeCode-PRODUCT_FORMULATION_STATEMENT
                  - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE
                  - gs1:ReferencedFileTypeCode-PRODUCT_IMAGE_FORMED
                  - gs1:ReferencedFileTypeCode-PRODUCT_LABEL_IMAGE
                  - gs1:ReferencedFileTypeCode-PRODUCT_WEBSITE
                  - gs1:ReferencedFileTypeCode-QR_CODE
                  - gs1:ReferencedFileTypeCode-QUALITY_CONTROL_PLAN
                  - gs1:ReferencedFileTypeCode-RECIPE_WEBSITE
                  - gs1:ReferencedFileTypeCode-RECYCLABILITY_ASSESSMENT_CERTIFICATE
                  - gs1:ReferencedFileTypeCode-REGULATORY_INSPECTION_AUDIT
                  - gs1:ReferencedFileTypeCode-RISK_ANALYSIS_DOCUMENT
                  - gs1:ReferencedFileTypeCode-SAFETY_DATA_SHEET
                  - gs1:ReferencedFileTypeCode-SAFETY_SUMMARY_SHEET
                  - gs1:ReferencedFileTypeCode-SAMPLE_SHIPPING_ORDER
                  - gs1:ReferencedFileTypeCode-SIDEKICK_IMAGE
                  - gs1:ReferencedFileTypeCode-SOCIAL_MEDIA_IMAGE
                  - gs1:ReferencedFileTypeCode-SUMMARY_OF_PRODUCT_CHARACTERISTICS
                  - gs1:ReferencedFileTypeCode-SUPPLEMENT_FACT_LABEL
                  - gs1:ReferencedFileTypeCode-TECHNICAL_DATA_SHEET
                  - gs1:ReferencedFileTypeCode-TECHNICAL_DRAWING
                  - gs1:ReferencedFileTypeCode-TESTING_METHODOLOGY_RESULTS
                  - gs1:ReferencedFileTypeCode-TRADE_ITEM_DESCRIPTION
                  - gs1:ReferencedFileTypeCode-TRADE_ITEM_IMAGE_WITH_DIMENSIONS
                  - gs1:ReferencedFileTypeCode-VIDEO
                  - gs1:ReferencedFileTypeCode-VISUAL_VERIFICATION_IMAGE
                  - gs1:ReferencedFileTypeCode-WARRANTY_INFORMATION
                  - gs1:ReferencedFileTypeCode-WEBSITE
                  - gs1:ReferencedFileTypeCode-ZOOM_VIEW
                  description: 'GS1 code list ReferencedFileTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: A code indicating the purpose or role of file (not a MIME type) that is being referenced, for example PRODUCT_LABEL_IMAGE. This code is used when the purpose of a file is not specified in the property.
            referencedFileURL:
              type: string
              format: uri
              description: Simple text string that refers to a resource on the internet, URLs may refer to documents, resources, people, etc.
      description: Link to a file or website containing additional information on product.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/referencedFile
    regulatedProductName:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: The prescribed, regulated or generic product name or denomination that describes the true nature of the product. For example for a food product in order to distinguish it from other foods according to country specific regulations.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/regulatedProductName
    reheatingClaim:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Indicates, with reference to the product branding, labelling or packaging whether a food product which is ready to eat can be reheated if required prior to consumption. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/reheatingClaim
    replacedByProduct:
      anyOf:
      - type: string
        format: uri
      - type: array
        items:
          type: string
          format: uri
      description: The product which permanently replaces the current product. This product is sent in the record for the original item that is being replaced. Points to Product entities.
      x-ngsi:
        type: Relationship
        model: https://ref.gs1.org/voc/replacedByProduct
    replacedProduct:
      anyOf:
      - type: string
        format: uri
      - type: array
        items:
          type: string
          format: uri
      description: Indicates the product identification of an item that is being permanently replaced by this product. Points to Product entities.
      x-ngsi:
        type: Relationship
        model: https://ref.gs1.org/voc/replacedProduct
    riboflavinPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Riboflavin per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/riboflavinPerNutrientBasis
    saltPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Salt per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/saltPerNutrientBasis
    saturatedFatPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Saturated fat per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/saturatedFatPerNutrientBasis
    seleniumPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Selenium per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/seleniumPerNutrientBasis
    sellByDate:
      type: string
      format: date
      description: The date specified by the manufacturer as the last date the retailer is to offer the product for sale to the consumer. The product should not be merchandised after this date.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/sellByDate
    servingSize:
      anyOf:
      - unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 QuantitativeValue.
          properties:
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: 'Measurement value specifying the serving size in which the information per nutrient has been stated. Example: Per 100 GRM.'
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/servingSize
    servingSizeDescription:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: 'A free text field specifying the serving size for which the nutrient information has been stated for example: per 1/3 cup (42 g).'
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/servingSizeDescription
    servingSuggestion:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Free text field for serving suggestion.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/servingSuggestion
    sizeCode:
      anyOf:
      - sizeCodeListCode:
          type: string
          description: Code specifying a size code list. Allowed code values are specified in GS1 Code List SizeCodeListCode .
        sizeCodeValue:
          type: string
          description: A code indicating the size of an object according to a specific code list. The applied code list is specified as additional information together with the size code.
      - type: array
        items:
          type: object
          description: GS1 SizeCodeDetails.
          properties:
            sizeCodeListCode:
              type: string
              description: Code specifying a size code list. Allowed code values are specified in GS1 Code List SizeCodeListCode .
            sizeCodeValue:
              type: string
              description: A code indicating the size of an object according to a specific code list. The applied code list is specified as additional information together with the size code.
      description: Links a product to one or more groupings of gs1:SizeCodeDetails representing the size value from a specified code list.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/sizeCode
    sodiumPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Sodium per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/sodiumPerNutrientBasis
    sourceAnimal:
      anyOf:
      - type: string
        enum:
        - gs1:SourceAnimalCode-ALLIGATOR
        - gs1:SourceAnimalCode-ASS
        - gs1:SourceAnimalCode-BEAR
        - gs1:SourceAnimalCode-BEEF_COW
        - gs1:SourceAnimalCode-BOAR
        - gs1:SourceAnimalCode-BUFFALO
        - gs1:SourceAnimalCode-CALF
        - gs1:SourceAnimalCode-CAMEL
        - gs1:SourceAnimalCode-CHICKEN
        - gs1:SourceAnimalCode-COCKEREL
        - gs1:SourceAnimalCode-COW
        - gs1:SourceAnimalCode-CROCODILE
        - gs1:SourceAnimalCode-DEER
        - gs1:SourceAnimalCode-DOG
        - gs1:SourceAnimalCode-DUCK
        - gs1:SourceAnimalCode-DUCKLING
        - gs1:SourceAnimalCode-FISH
        - gs1:SourceAnimalCode-FOWL
        - gs1:SourceAnimalCode-FROG
        - gs1:SourceAnimalCode-GOAT
        - gs1:SourceAnimalCode-GOOSE
        - gs1:SourceAnimalCode-GROUSE
        - gs1:SourceAnimalCode-GUINEAFOWL
        - gs1:SourceAnimalCode-HARE
        - gs1:SourceAnimalCode-HORSE
        - gs1:SourceAnimalCode-INVERTEBRATE
        - gs1:SourceAnimalCode-LAMB
        - gs1:SourceAnimalCode-LAND_SNAIL
        - gs1:SourceAnimalCode-MILK_COW
        - gs1:SourceAnimalCode-MOOSE
        - gs1:SourceAnimalCode-OSTRICH
        - gs1:SourceAnimalCode-OTHER
        - gs1:SourceAnimalCode-PARTRIDGE
        - gs1:SourceAnimalCode-PHEASANT
        - gs1:SourceAnimalCode-PIGEON
        - gs1:SourceAnimalCode-PORK
        - gs1:SourceAnimalCode-POUSSIN
        - gs1:SourceAnimalCode-QUAIL
        - gs1:SourceAnimalCode-RABBIT
        - gs1:SourceAnimalCode-RAT
        - gs1:SourceAnimalCode-REINDEER
        - gs1:SourceAnimalCode-ROE_DEER
        - gs1:SourceAnimalCode-SHEEP
        - gs1:SourceAnimalCode-SHELLFISH
        - gs1:SourceAnimalCode-SNAKE
        - gs1:SourceAnimalCode-SNIPE
        - gs1:SourceAnimalCode-SPARROW
        - gs1:SourceAnimalCode-THRUSH
        - gs1:SourceAnimalCode-TURKEY
        - gs1:SourceAnimalCode-TURTLE
        - gs1:SourceAnimalCode-WOODCOCK
        - gs1:SourceAnimalCode-YAK
        description: 'GS1 code list SourceAnimalCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:SourceAnimalCode-ALLIGATOR
          - gs1:SourceAnimalCode-ASS
          - gs1:SourceAnimalCode-BEAR
          - gs1:SourceAnimalCode-BEEF_COW
          - gs1:SourceAnimalCode-BOAR
          - gs1:SourceAnimalCode-BUFFALO
          - gs1:SourceAnimalCode-CALF
          - gs1:SourceAnimalCode-CAMEL
          - gs1:SourceAnimalCode-CHICKEN
          - gs1:SourceAnimalCode-COCKEREL
          - gs1:SourceAnimalCode-COW
          - gs1:SourceAnimalCode-CROCODILE
          - gs1:SourceAnimalCode-DEER
          - gs1:SourceAnimalCode-DOG
          - gs1:SourceAnimalCode-DUCK
          - gs1:SourceAnimalCode-DUCKLING
          - gs1:SourceAnimalCode-FISH
          - gs1:SourceAnimalCode-FOWL
          - gs1:SourceAnimalCode-FROG
          - gs1:SourceAnimalCode-GOAT
          - gs1:SourceAnimalCode-GOOSE
          - gs1:SourceAnimalCode-GROUSE
          - gs1:SourceAnimalCode-GUINEAFOWL
          - gs1:SourceAnimalCode-HARE
          - gs1:SourceAnimalCode-HORSE
          - gs1:SourceAnimalCode-INVERTEBRATE
          - gs1:SourceAnimalCode-LAMB
          - gs1:SourceAnimalCode-LAND_SNAIL
          - gs1:SourceAnimalCode-MILK_COW
          - gs1:SourceAnimalCode-MOOSE
          - gs1:SourceAnimalCode-OSTRICH
          - gs1:SourceAnimalCode-OTHER
          - gs1:SourceAnimalCode-PARTRIDGE
          - gs1:SourceAnimalCode-PHEASANT
          - gs1:SourceAnimalCode-PIGEON
          - gs1:SourceAnimalCode-PORK
          - gs1:SourceAnimalCode-POUSSIN
          - gs1:SourceAnimalCode-QUAIL
          - gs1:SourceAnimalCode-RABBIT
          - gs1:SourceAnimalCode-RAT
          - gs1:SourceAnimalCode-REINDEER
          - gs1:SourceAnimalCode-ROE_DEER
          - gs1:SourceAnimalCode-SHEEP
          - gs1:SourceAnimalCode-SHELLFISH
          - gs1:SourceAnimalCode-SNAKE
          - gs1:SourceAnimalCode-SNIPE
          - gs1:SourceAnimalCode-SPARROW
          - gs1:SourceAnimalCode-THRUSH
          - gs1:SourceAnimalCode-TURKEY
          - gs1:SourceAnimalCode-TURTLE
          - gs1:SourceAnimalCode-WOODCOCK
          - gs1:SourceAnimalCode-YAK
          description: 'GS1 code list SourceAnimalCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Code indicating the source of raw material used to produce the food product, for example a GOAT for milk. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/sourceAnimal
    starchPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Starch per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/starchPerNutrientBasis
    sugarsPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Sugars per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/sugarsPerNutrientBasis
    supplierSpecifiedMinimumConsumerStorageDays:
      type: integer
      description: Represents the number of days between a product's sell by date and its use by date.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/supplierSpecifiedMinimumConsumerStorageDays
    targetMarket:
      anyOf:
      - consumerFirstAvailabilityDateTime:
          type: string
          format: date-time
          description: The first date/time that the buyer is allowed to sell the product to consumers. Usually related to a specific geography. ISO 8601 date format CCYY-MM-DDTHH:MM:SS.
        targetMarketCountries:
          anyOf:
          - type: object
            description: GS1 Country.
            properties:
              countryCode:
                type: string
                description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
              countrySubdivisionCode:
                type: string
                description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
          - type: array
            items:
              type: object
              description: GS1 Country.
              properties:
                countryCode:
                  type: string
                  description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
                countrySubdivisionCode:
                  type: string
                  description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
          description: List of countries representing the target market for a particular release date indicated by gs1:consumerFirstAvailabilityDateTime
      - type: array
        items:
          type: object
          description: GS1 TargetMarketDetails.
          properties:
            consumerFirstAvailabilityDateTime:
              type: string
              format: date-time
              description: The first date/time that the buyer is allowed to sell the product to consumers. Usually related to a specific geography. ISO 8601 date format CCYY-MM-DDTHH:MM:SS.
            targetMarketCountries:
              anyOf:
              - type: object
                description: GS1 Country.
                properties:
                  countryCode:
                    type: string
                    description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
                  countrySubdivisionCode:
                    type: string
                    description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
              - type: array
                items:
                  type: object
                  description: GS1 Country.
                  properties:
                    countryCode:
                      type: string
                      description: A short text string code (see values defined in ISO 3166) specifying the country in which a processing or other activity is performed, for example processing, bottling, manufacturing.
                    countrySubdivisionCode:
                      type: string
                      description: A short text string code (see values defined in ISO 3166_2) specifying the country subdivision in which an activity is performed, for example processing, bottling, manufacturing.
              description: List of countries representing the target market for a particular release date indicated by gs1:consumerFirstAvailabilityDateTime
      description: Relates to a set of target market details (product release date and associated countries)
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/targetMarket
    thiaminPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Thiamin per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/thiaminPerNutrientBasis
    transFatPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Trans Fat per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/transFatPerNutrientBasis
    variantDescription:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Free text field used to identify the variant of the product. Variants are the distinguishing characteristics that differentiate products with the same brand and size including such things as the particular flavour, fragrance, taste.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/variantDescription
    vitaminAPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Vitamin A per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/vitaminAPerNutrientBasis
    vitaminB12PerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Vitamin B12 per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/vitaminB12PerNutrientBasis
    vitaminB6PerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Vitamin B6 per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/vitaminB6PerNutrientBasis
    vitaminCPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Vitamin C per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/vitaminCPerNutrientBasis
    vitaminDPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Vitamin D per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/vitaminDPerNutrientBasis
    vitaminEPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Vitamin E per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/vitaminEPerNutrientBasis
    vitaminKPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Vitamin K per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/vitaminKPerNutrientBasis
    warningCopyDescription:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Warning information is additional information that outlines special requirements, warning and caution information printed on the package.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/warningCopyDescription
    zincPerNutrientBasis:
      anyOf:
      - dailyValueIntakePercent:
          type: number
          description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
        unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 NutritionMeasurementType.
          properties:
            dailyValueIntakePercent:
              type: number
              description: The percentage of the recommended daily intake of a nutrient as recommended by authorities of the target market. Is expressed relative to the serving size and base daily value intake.
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: Zinc per specified nutrient basis quantity.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/zincPerNutrientBasis
    alcoholicBeverageSubregion:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: A legally defined geographical region where the grapes for a wine were grown also known as an appellation. It is recommended to populate this property with an ISO 3166-2 code to indicate country and subdivision. Defined for the GS1 subclass Beverage (use with gs1Class Beverage).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/alcoholicBeverageSubregion
    beverageVintage:
      type: string
      description: The year in which the majority of ingredients are harvested and/or the alcoholic beverage is produced. Determination as to whether the vintage year is the harvest date or production date is according to requirements in the Target Market. Defined for the GS1 subclass Beverage (use with gs1Class Beverage).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/beverageVintage
    isCarbonated:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Used to identify whether or not a beverage product is naturally effervescent or has been made effervescent by the addition of carbon dioxide gas. Defined for the GS1 subclass Beverage (use with gs1Class Beverage). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isCarbonated
    isDecaffeinated:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: The descriptive term that is used by the product manufacturer to identify whether or not the product contains caffeine. Defined for the GS1 subclass Beverage (use with gs1Class Beverage). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isDecaffeinated
    isFromConcentrate:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Used to identify whether or not the product claims to be made from a concentrated formulation. Defined for the GS1 subclass Beverage (use with gs1Class Beverage). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isFromConcentrate
    isVintage:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Identifies whether the product makes claim to being vintage. Defined for the GS1 subclass Beverage (use with gs1Class Beverage). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isVintage
    percentageOfAlcoholByVolume:
      type: number
      description: The percentage of alcohol contained in product. Defined for the GS1 subclass Beverage (use with gs1Class Beverage).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/percentageOfAlcoholByVolume
    sweetnessLevelOfAlcoholicBeverage:
      anyOf:
      - type: string
        enum:
        - gs1:SweetnessLevelOfAlcoholicBeverageCode-BRUT
        - gs1:SweetnessLevelOfAlcoholicBeverageCode-BRUT_NATURE
        - gs1:SweetnessLevelOfAlcoholicBeverageCode-DRY
        - gs1:SweetnessLevelOfAlcoholicBeverageCode-EXTRA_BRUT
        - gs1:SweetnessLevelOfAlcoholicBeverageCode-EXTRA_DRY
        - gs1:SweetnessLevelOfAlcoholicBeverageCode-MEDIUM
        - gs1:SweetnessLevelOfAlcoholicBeverageCode-MEDIUM_DRY
        - gs1:SweetnessLevelOfAlcoholicBeverageCode-OFF_DRY
        - gs1:SweetnessLevelOfAlcoholicBeverageCode-OTHER
        - gs1:SweetnessLevelOfAlcoholicBeverageCode-SWEET
        description: 'GS1 code list SweetnessLevelOfAlcoholicBeverageCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:SweetnessLevelOfAlcoholicBeverageCode-BRUT
          - gs1:SweetnessLevelOfAlcoholicBeverageCode-BRUT_NATURE
          - gs1:SweetnessLevelOfAlcoholicBeverageCode-DRY
          - gs1:SweetnessLevelOfAlcoholicBeverageCode-EXTRA_BRUT
          - gs1:SweetnessLevelOfAlcoholicBeverageCode-EXTRA_DRY
          - gs1:SweetnessLevelOfAlcoholicBeverageCode-MEDIUM
          - gs1:SweetnessLevelOfAlcoholicBeverageCode-MEDIUM_DRY
          - gs1:SweetnessLevelOfAlcoholicBeverageCode-OFF_DRY
          - gs1:SweetnessLevelOfAlcoholicBeverageCode-OTHER
          - gs1:SweetnessLevelOfAlcoholicBeverageCode-SWEET
          description: 'GS1 code list SweetnessLevelOfAlcoholicBeverageCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Indicates the descriptive term that is used by the product manufacturer to identify the sweetness of the alcoholic beverage. These are sometimes placed on a label. In some markets, the term is based on the amount of sugar content according to local regulation. Defined for the GS1 subclass Beverage (use with gs1Class Beverage). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/sweetnessLevelOfAlcoholicBeverage
    vintner:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: The person hired by a winery or wine company who is responsible for many of the processes in the preparation, taste and quality of the wine produced. The science of wine making is referred to as oenology. The vintner is the oenologist. Defined for the GS1 subclass Beverage (use with gs1Class Beverage).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/vintner
    isPittedStoned:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: The descriptive term that is used by the product manufacturer to identify whether or not a fruit or vegetable product has been de-stoned or pitted prior to being offered for sale. Defined for the GS1 subclass FruitsVegetables (use with gs1Class FruitsVegetables). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isPittedStoned
    isSeedless:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Determines whether the product is seedless as grown. Defined for the GS1 subclass FruitsVegetables (use with gs1Class FruitsVegetables). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isSeedless
    isShelledPeeled:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: The descriptive term that is used by the product manufacturer to identify whether or not the product or its contents have been shelled/peeled prior to being offered for sale. Defined for the GS1 subclass FruitsVegetables (use with gs1Class FruitsVegetables). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isShelledPeeled
    isWashedReadyToEat:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Determines whether product has been prewashed and is ready to eat. Defined for the GS1 subclass FruitsVegetables (use with gs1Class FruitsVegetables). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isWashedReadyToEat
    maturationMethod:
      anyOf:
      - type: string
        enum:
        - gs1:MaturationMethodCode-JET_FRESH
        - gs1:MaturationMethodCode-PRECONDITIONED
        - gs1:MaturationMethodCode-TREE_VINE_RIPE
        description: 'GS1 code list MaturationMethodCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:MaturationMethodCode-JET_FRESH
          - gs1:MaturationMethodCode-PRECONDITIONED
          - gs1:MaturationMethodCode-TREE_VINE_RIPE
          description: 'GS1 code list MaturationMethodCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: The method of maturity for the item for example tree ripened or jet fresh. Defined for the GS1 subclass FruitsVegetables (use with gs1Class FruitsVegetables). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/maturationMethod
    anatomicalForm:
      anyOf:
      - type: string
        enum:
        - gs1:AnatomicalFormCode-BELLY
        - gs1:AnatomicalFormCode-BLOOD
        - gs1:AnatomicalFormCode-BONE
        - gs1:AnatomicalFormCode-BRAIN
        - gs1:AnatomicalFormCode-CARCASS_NONPOULTRY
        - gs1:AnatomicalFormCode-DIAPHRAM
        - gs1:AnatomicalFormCode-ESOPHAGUS
        - gs1:AnatomicalFormCode-FAT
        - gs1:AnatomicalFormCode-FEET
        - gs1:AnatomicalFormCode-FOREQUARTER
        - gs1:AnatomicalFormCode-GIZZARD
        - gs1:AnatomicalFormCode-HEAD
        - gs1:AnatomicalFormCode-HEADMEAT_CHEEKMEAT
        - gs1:AnatomicalFormCode-HEART
        - gs1:AnatomicalFormCode-HINDQUARTER
        - gs1:AnatomicalFormCode-HORN
        - gs1:AnatomicalFormCode-INTESTINE_LARGE
        - gs1:AnatomicalFormCode-INTESTINE_SMALL
        - gs1:AnatomicalFormCode-KIDNEY
        - gs1:AnatomicalFormCode-LIPS
        - gs1:AnatomicalFormCode-LIVER
        - gs1:AnatomicalFormCode-LUNGS
        - gs1:AnatomicalFormCode-MIXED_OFFAL
        - gs1:AnatomicalFormCode-MIXED_PARTS_FOR_GROUNDING_MINCING
        - gs1:AnatomicalFormCode-NECK
        - gs1:AnatomicalFormCode-PANCREAS
        - gs1:AnatomicalFormCode-SKIN
        - gs1:AnatomicalFormCode-STOMACH
        - gs1:AnatomicalFormCode-TAIL
        - gs1:AnatomicalFormCode-TENDONS
        - gs1:AnatomicalFormCode-TESTICLES
        - gs1:AnatomicalFormCode-THYMUS
        - gs1:AnatomicalFormCode-TONGUE
        - gs1:AnatomicalFormCode-TRIPE
        - gs1:AnatomicalFormCode-UNCLASSIFIED
        - gs1:AnatomicalFormCode-UNIDENTIFIED
        - gs1:AnatomicalFormCode-WHOLE_BIRD
        - gs1:AnatomicalFormCode-WHOLE_MUSCLE_NONPOULTRY_MEATPART_PIECE
        - gs1:AnatomicalFormCode-WHOLE_MUSCLE_POULTRY_PART
        - gs1:AnatomicalFormCode-WHOLE_MUSCLE_PRIMAL
        - gs1:AnatomicalFormCode-WHOLE_MUSCLE_RIBCUT
        - gs1:AnatomicalFormCode-WHOLE_MUSCLE_ROASTCUT
        - gs1:AnatomicalFormCode-WHOLE_MUSCLE_SLICE_CHOPCUT
        - gs1:AnatomicalFormCode-WHOLE_MUSCLE_SLICE_CUTLET
        - gs1:AnatomicalFormCode-WHOLE_MUSCLE_STEAK_CHOPCUT
        - gs1:AnatomicalFormCode-WHOLE_MUSCLE_SUBPRIMAL
        description: 'GS1 code list AnatomicalFormCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:AnatomicalFormCode-BELLY
          - gs1:AnatomicalFormCode-BLOOD
          - gs1:AnatomicalFormCode-BONE
          - gs1:AnatomicalFormCode-BRAIN
          - gs1:AnatomicalFormCode-CARCASS_NONPOULTRY
          - gs1:AnatomicalFormCode-DIAPHRAM
          - gs1:AnatomicalFormCode-ESOPHAGUS
          - gs1:AnatomicalFormCode-FAT
          - gs1:AnatomicalFormCode-FEET
          - gs1:AnatomicalFormCode-FOREQUARTER
          - gs1:AnatomicalFormCode-GIZZARD
          - gs1:AnatomicalFormCode-HEAD
          - gs1:AnatomicalFormCode-HEADMEAT_CHEEKMEAT
          - gs1:AnatomicalFormCode-HEART
          - gs1:AnatomicalFormCode-HINDQUARTER
          - gs1:AnatomicalFormCode-HORN
          - gs1:AnatomicalFormCode-INTESTINE_LARGE
          - gs1:AnatomicalFormCode-INTESTINE_SMALL
          - gs1:AnatomicalFormCode-KIDNEY
          - gs1:AnatomicalFormCode-LIPS
          - gs1:AnatomicalFormCode-LIVER
          - gs1:AnatomicalFormCode-LUNGS
          - gs1:AnatomicalFormCode-MIXED_OFFAL
          - gs1:AnatomicalFormCode-MIXED_PARTS_FOR_GROUNDING_MINCING
          - gs1:AnatomicalFormCode-NECK
          - gs1:AnatomicalFormCode-PANCREAS
          - gs1:AnatomicalFormCode-SKIN
          - gs1:AnatomicalFormCode-STOMACH
          - gs1:AnatomicalFormCode-TAIL
          - gs1:AnatomicalFormCode-TENDONS
          - gs1:AnatomicalFormCode-TESTICLES
          - gs1:AnatomicalFormCode-THYMUS
          - gs1:AnatomicalFormCode-TONGUE
          - gs1:AnatomicalFormCode-TRIPE
          - gs1:AnatomicalFormCode-UNCLASSIFIED
          - gs1:AnatomicalFormCode-UNIDENTIFIED
          - gs1:AnatomicalFormCode-WHOLE_BIRD
          - gs1:AnatomicalFormCode-WHOLE_MUSCLE_NONPOULTRY_MEATPART_PIECE
          - gs1:AnatomicalFormCode-WHOLE_MUSCLE_POULTRY_PART
          - gs1:AnatomicalFormCode-WHOLE_MUSCLE_PRIMAL
          - gs1:AnatomicalFormCode-WHOLE_MUSCLE_RIBCUT
          - gs1:AnatomicalFormCode-WHOLE_MUSCLE_ROASTCUT
          - gs1:AnatomicalFormCode-WHOLE_MUSCLE_SLICE_CHOPCUT
          - gs1:AnatomicalFormCode-WHOLE_MUSCLE_SLICE_CUTLET
          - gs1:AnatomicalFormCode-WHOLE_MUSCLE_STEAK_CHOPCUT
          - gs1:AnatomicalFormCode-WHOLE_MUSCLE_SUBPRIMAL
          description: 'GS1 code list AnatomicalFormCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Describes the meat product in terms of whether it is the whole animal or part of the animal which has been cut such as the muscle, bone, organ, or fat. Defined for the GS1 subclass MeatPoultry (use with gs1Class MeatPoultry). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/anatomicalForm
    bonelessClaim:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: The descriptive term that is used by the product manufacturer to identify whether the product makes a specific claim to contain no bones. Defined for the GS1 subclass MeatPoultry (use with gs1Class MeatPoultry). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/bonelessClaim
    meatPoultryType:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: The fish, meat, or poultry type for this food and beverage item. Defined for the GS1 subclass MeatPoultry (use with gs1Class MeatPoultry).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/meatPoultryType
    minimumMeatPoultryContent:
      anyOf:
      - unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 QuantitativeValue.
          properties:
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: The minimum amount of fish, meat or poultry contained in a food and beverage product expressed as a measurement. Defined for the GS1 subclass MeatPoultry (use with gs1Class MeatPoultry).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/minimumMeatPoultryContent
    cheeseFirmness:
      anyOf:
      - type: string
        enum:
        - gs1:CheeseFirmnessCode-EXTRA_HARD
        - gs1:CheeseFirmnessCode-FIRM_SEMIHARD
        - gs1:CheeseFirmnessCode-HARD
        - gs1:CheeseFirmnessCode-SOFT
        - gs1:CheeseFirmnessCode-UNIDENTIFIED
        description: 'GS1 code list CheeseFirmnessCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:CheeseFirmnessCode-EXTRA_HARD
          - gs1:CheeseFirmnessCode-FIRM_SEMIHARD
          - gs1:CheeseFirmnessCode-HARD
          - gs1:CheeseFirmnessCode-SOFT
          - gs1:CheeseFirmnessCode-UNIDENTIFIED
          description: 'GS1 code list CheeseFirmnessCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: The firmness of the cheese product for example EXTRA_HARD. Defined for the GS1 subclass MilkButterCreamYogurtCheeseEggsSubstitutes (use with gs1Class MilkButterCreamYogurtCheeseEggsSubstitutes). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/cheeseFirmness
    cheeseMaturationPeriodDescription:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: A descriptive way to specify a date range as some cheeses are matured over a period of time, but not an exact period. For example 3 to 4 weeks, over 1 year etc. The term maturation is also known in other markets as Aged. Defined for the GS1 subclass MilkButterCreamYogurtCheeseEggsSubstitutes (use with gs1Class MilkButterCreamYogurtCheeseEggsSubstitutes).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/cheeseMaturationPeriodDescription
    fatInMilkContent:
      type: number
      description: The percentage of fat contained in milk content of the product. Defined for the GS1 subclass MilkButterCreamYogurtCheeseEggsSubstitutes (use with gs1Class MilkButterCreamYogurtCheeseEggsSubstitutes).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/fatInMilkContent
    fatpercentageInDryMatter:
      type: number
      description: The amount of fat contained in the base product expressed in percentage. Defined for the GS1 subclass MilkButterCreamYogurtCheeseEggsSubstitutes (use with gs1Class MilkButterCreamYogurtCheeseEggsSubstitutes).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/fatpercentageInDryMatter
    isHomogenised:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: A The indication whether or not the milk used was actively homogenised. The homogenisation of milk is a technical process in the dairy. The milk fat is milled to such an extent that further creaming is prevented. Defined for the GS1 subclass MilkButterCreamYogurtCheeseEggsSubstitutes (use with gs1Class MilkButterCreamYogurtCheeseEggsSubstitutes). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isHomogenised
    isRindEdible:
      anyOf:
      - type: string
        enum:
        - gs1:NonbinaryLogicCode-FALSE
        - gs1:NonbinaryLogicCode-NOT_APPLICABLE
        - gs1:NonbinaryLogicCode-TRUE
        - gs1:NonbinaryLogicCode-UNSPECIFIED
        description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:NonbinaryLogicCode-FALSE
          - gs1:NonbinaryLogicCode-NOT_APPLICABLE
          - gs1:NonbinaryLogicCode-TRUE
          - gs1:NonbinaryLogicCode-UNSPECIFIED
          description: 'GS1 code list NonbinaryLogicCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: An indicator whether or not the cheese rind is edible. Some cheeses are coated in plastic or their surface is treated with other traditional substances to increase their shelf life. This can result in the rind no longer being edible. Defined for the GS1 subclass MilkButterCreamYogurtCheeseEggsSubstitutes (use with gs1Class MilkButterCreamYogurtCheeseEggsSubstitutes). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isRindEdible
    sharpnessOfCheese:
      anyOf:
      - type: string
        enum:
        - gs1:SharpnessOfCheeseCode-EXTRA_EXTRA_SHARP
        - gs1:SharpnessOfCheeseCode-EXTRA_SHARP
        - gs1:SharpnessOfCheeseCode-MILD
        - gs1:SharpnessOfCheeseCode-REGULAR
        - gs1:SharpnessOfCheeseCode-SHARP
        - gs1:SharpnessOfCheeseCode-UNCLASSIFIED
        description: 'GS1 code list SharpnessOfCheeseCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:SharpnessOfCheeseCode-EXTRA_EXTRA_SHARP
          - gs1:SharpnessOfCheeseCode-EXTRA_SHARP
          - gs1:SharpnessOfCheeseCode-MILD
          - gs1:SharpnessOfCheeseCode-REGULAR
          - gs1:SharpnessOfCheeseCode-SHARP
          - gs1:SharpnessOfCheeseCode-UNCLASSIFIED
          description: 'GS1 code list SharpnessOfCheeseCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: The descriptive term that is used by the product manufacturer to identify the sharpness of the taste of the product for example EXTRA_SHARP. Usually the longer the aging of the product, the sharper the taste. Defined for the GS1 subclass MilkButterCreamYogurtCheeseEggsSubstitutes (use with gs1Class MilkButterCreamYogurtCheeseEggsSubstitutes). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/sharpnessOfCheese
    catchZone:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Free text field describing the sea zone from which the product was caught in. Defined for the GS1 subclass Seafood (use with gs1Class Seafood).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/catchZone
    fishType:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: The type of fish for example Sea bass. Defined for the GS1 subclass Seafood (use with gs1Class Seafood).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/fishType
    freshOrSeawaterFarmed:
      anyOf:
      - type: string
        enum:
        - gs1:FreshOrSeawaterFarmedCode-FRESHWATER_FARMED
        - gs1:FreshOrSeawaterFarmedCode-SEAWATER_FARMED
        - gs1:FreshOrSeawaterFarmedCode-UNCLASSIFIED
        - gs1:FreshOrSeawaterFarmedCode-UNIDENTIFIED
        description: 'GS1 code list FreshOrSeawaterFarmedCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:FreshOrSeawaterFarmedCode-FRESHWATER_FARMED
          - gs1:FreshOrSeawaterFarmedCode-SEAWATER_FARMED
          - gs1:FreshOrSeawaterFarmedCode-UNCLASSIFIED
          - gs1:FreshOrSeawaterFarmedCode-UNIDENTIFIED
          description: 'GS1 code list FreshOrSeawaterFarmedCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: A code determining whether the fish originated from the sea or was farmed. Defined for the GS1 subclass Seafood (use with gs1Class Seafood). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/freshOrSeawaterFarmed
    minimumFishContent:
      anyOf:
      - unitCode:
          type: string
          description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
        value:
          type: number
          description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      - type: array
        items:
          type: object
          description: GS1 QuantitativeValue.
          properties:
            unitCode:
              type: string
              description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
            value:
              type: number
              description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: The minimum amount of fish contained in a food and beverage product expressed as a measurement. Defined for the GS1 subclass Seafood (use with gs1Class Seafood).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/minimumFishContent
  type: object
  description: A food, beverage or tobacco product. (GS1 Web Vocabulary 1.18 class gs1:FoodBeverageTobaccoProduct, with the properties of its subclasses Beverage, FruitsVegetables, MeatPoultry, MilkButterCreamYogurtCheeseEggsSubstitutes, Seafood. Property names verbatim.)
  required:
  - id
  - type
  - gs1Class
  x-version: 0.0.1
  x-model-tags: GS1,GS1WebVocabulary,Retail,ProductData
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gs1-web-vocabulary/models/FoodBeverageTobaccoProduct/schema.json
  x-license-url: https://spdx.org/licenses/Apache-2.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### FoodBeverageTobaccoProduct NGSI-v2 key-values Example

Here is an example of a FoodBeverageTobaccoProduct in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:FoodBeverageTobaccoProduct:gtin-03017620422003",
  "type": "FoodBeverageTobaccoProduct",
  "gs1Class": [
    "FoodBeverageTobaccoProduct"
  ],
  "gtin": "03017620422003",
  "productName": {
    "en": "Nutella",
    "fr": "Nutella",
    "it": "Nutella"
  },
  "functionalName": {
    "en": "Hazelnut And Cocoa Spread"
  },
  "brand": {
    "brandName": {
      "en": "Nutella"
    }
  },
  "netContent": {
    "value": 400,
    "unitCode": "GRM"
  },
  "hasAllergen": [
    {
      "allergenType": "gs1:AllergenTypeCode-AM",
      "allergenLevelOfContainmentCode": "gs1:LevelOfContainmentCode-CONTAINS"
    },
    {
      "allergenType": "gs1:AllergenTypeCode-AN",
      "allergenLevelOfContainmentCode": "gs1:LevelOfContainmentCode-CONTAINS"
    },
    {
      "allergenType": "gs1:AllergenTypeCode-AY",
      "allergenLevelOfContainmentCode": "gs1:LevelOfContainmentCode-CONTAINS"
    }
  ],
  "nutrientBasisQuantity": [
    {
      "value": 100,
      "unitCode": "GRM"
    }
  ],
  "nutrientBasisQuantityType": [
    "gs1:NutrientBasisQuantityCode-BY_MEASURE"
  ],
  "energyPerNutrientBasis": [
    {
      "value": 2252,
      "unitCode": "KJO"
    },
    {
      "value": 539,
      "unitCode": "E14"
    }
  ],
  "fatPerNutrientBasis": [
    {
      "value": 30.9,
      "unitCode": "GRM"
    }
  ],
  "saturatedFatPerNutrientBasis": [
    {
      "value": 10.6,
      "unitCode": "GRM"
    }
  ],
  "carbohydratesPerNutrientBasis": [
    {
      "value": 57.5,
      "unitCode": "GRM"
    }
  ],
  "sugarsPerNutrientBasis": [
    {
      "value": 56.3,
      "unitCode": "GRM"
    }
  ],
  "proteinPerNutrientBasis": [
    {
      "value": 6.3,
      "unitCode": "GRM"
    }
  ],
  "saltPerNutrientBasis": [
    {
      "value": 0.107,
      "unitCode": "GRM"
    }
  ],
  "targetMarket": [
    {
      "targetMarketCountries": [
        {
          "countryCode": "BE"
        },
        {
          "countryCode": "DE"
        },
        {
          "countryCode": "FR"
        },
        {
          "countryCode": "LU"
        }
      ]
    }
  ],
  "source": "Open Food Facts product 3017620422003 (https://world.openfoodfacts.org/product/3017620422003), © Open Food Facts contributors, Open Database License (ODbL). Only label facts are used: names, brand, net content, allergens, nutrition per 100 g (energy, fat, saturated fat, carbohydrates, sugars, protein, salt) and the countries where the product is recorded as sold (used as target market). Mapped to GS1 Web Vocabulary 1.18, Apache-2.0."
}
```

</details>

#### FoodBeverageTobaccoProduct NGSI-v2 normalized Example

Here is an example of a FoodBeverageTobaccoProduct in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:FoodBeverageTobaccoProduct:gtin-03017620422003",
  "type": "FoodBeverageTobaccoProduct",
  "gs1Class": {
    "type": "StructuredValue",
    "value": [
      "FoodBeverageTobaccoProduct"
    ]
  },
  "gtin": {
    "type": "Text",
    "value": "03017620422003"
  },
  "productName": {
    "type": "StructuredValue",
    "value": {
      "en": "Nutella",
      "fr": "Nutella",
      "it": "Nutella"
    }
  },
  "functionalName": {
    "type": "StructuredValue",
    "value": {
      "en": "Hazelnut And Cocoa Spread"
    }
  },
  "brand": {
    "type": "StructuredValue",
    "value": {
      "brandName": {
        "en": "Nutella"
      }
    }
  },
  "netContent": {
    "type": "StructuredValue",
    "value": {
      "value": 400,
      "unitCode": "GRM"
    }
  },
  "hasAllergen": {
    "type": "StructuredValue",
    "value": [
      {
        "allergenType": "gs1:AllergenTypeCode-AM",
        "allergenLevelOfContainmentCode": "gs1:LevelOfContainmentCode-CONTAINS"
      },
      {
        "allergenType": "gs1:AllergenTypeCode-AN",
        "allergenLevelOfContainmentCode": "gs1:LevelOfContainmentCode-CONTAINS"
      },
      {
        "allergenType": "gs1:AllergenTypeCode-AY",
        "allergenLevelOfContainmentCode": "gs1:LevelOfContainmentCode-CONTAINS"
      }
    ]
  },
  "nutrientBasisQuantity": {
    "type": "StructuredValue",
    "value": [
      {
        "value": 100,
        "unitCode": "GRM"
      }
    ]
  },
  "nutrientBasisQuantityType": {
    "type": "StructuredValue",
    "value": [
      "gs1:NutrientBasisQuantityCode-BY_MEASURE"
    ]
  },
  "energyPerNutrientBasis": {
    "type": "StructuredValue",
    "value": [
      {
        "value": 2252,
        "unitCode": "KJO"
      },
      {
        "value": 539,
        "unitCode": "E14"
      }
    ]
  },
  "fatPerNutrientBasis": {
    "type": "StructuredValue",
    "value": [
      {
        "value": 30.9,
        "unitCode": "GRM"
      }
    ]
  },
  "saturatedFatPerNutrientBasis": {
    "type": "StructuredValue",
    "value": [
      {
        "value": 10.6,
        "unitCode": "GRM"
      }
    ]
  },
  "carbohydratesPerNutrientBasis": {
    "type": "StructuredValue",
    "value": [
      {
        "value": 57.5,
        "unitCode": "GRM"
      }
    ]
  },
  "sugarsPerNutrientBasis": {
    "type": "StructuredValue",
    "value": [
      {
        "value": 56.3,
        "unitCode": "GRM"
      }
    ]
  },
  "proteinPerNutrientBasis": {
    "type": "StructuredValue",
    "value": [
      {
        "value": 6.3,
        "unitCode": "GRM"
      }
    ]
  },
  "saltPerNutrientBasis": {
    "type": "StructuredValue",
    "value": [
      {
        "value": 0.107,
        "unitCode": "GRM"
      }
    ]
  },
  "targetMarket": {
    "type": "StructuredValue",
    "value": [
      {
        "targetMarketCountries": [
          {
            "countryCode": "BE"
          },
          {
            "countryCode": "DE"
          },
          {
            "countryCode": "FR"
          },
          {
            "countryCode": "LU"
          }
        ]
      }
    ]
  },
  "source": {
    "type": "Text",
    "value": "Open Food Facts product 3017620422003 (https://world.openfoodfacts.org/product/3017620422003), © Open Food Facts contributors, Open Database License (ODbL). Only label facts are used: names, brand, net content, allergens, nutrition per 100 g (energy, fat, saturated fat, carbohydrates, sugars, protein, salt) and the countries where the product is recorded as sold (used as target market). Mapped to GS1 Web Vocabulary 1.18, Apache-2.0."
  }
}
```

</details>

#### FoodBeverageTobaccoProduct NGSI-LD key-values Example

Here is an example of a FoodBeverageTobaccoProduct in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:FoodBeverageTobaccoProduct:gtin-03017620422003",
  "type": "FoodBeverageTobaccoProduct",
  "gs1Class": [
    "FoodBeverageTobaccoProduct"
  ],
  "gtin": "03017620422003",
  "productName": {
    "en": "Nutella",
    "fr": "Nutella",
    "it": "Nutella"
  },
  "functionalName": {
    "en": "Hazelnut And Cocoa Spread"
  },
  "brand": {
    "brandName": {
      "en": "Nutella"
    }
  },
  "netContent": {
    "value": 400,
    "unitCode": "GRM"
  },
  "hasAllergen": [
    {
      "allergenType": "gs1:AllergenTypeCode-AM",
      "allergenLevelOfContainmentCode": "gs1:LevelOfContainmentCode-CONTAINS"
    },
    {
      "allergenType": "gs1:AllergenTypeCode-AN",
      "allergenLevelOfContainmentCode": "gs1:LevelOfContainmentCode-CONTAINS"
    },
    {
      "allergenType": "gs1:AllergenTypeCode-AY",
      "allergenLevelOfContainmentCode": "gs1:LevelOfContainmentCode-CONTAINS"
    }
  ],
  "nutrientBasisQuantity": [
    {
      "value": 100,
      "unitCode": "GRM"
    }
  ],
  "nutrientBasisQuantityType": [
    "gs1:NutrientBasisQuantityCode-BY_MEASURE"
  ],
  "energyPerNutrientBasis": [
    {
      "value": 2252,
      "unitCode": "KJO"
    },
    {
      "value": 539,
      "unitCode": "E14"
    }
  ],
  "fatPerNutrientBasis": [
    {
      "value": 30.9,
      "unitCode": "GRM"
    }
  ],
  "saturatedFatPerNutrientBasis": [
    {
      "value": 10.6,
      "unitCode": "GRM"
    }
  ],
  "carbohydratesPerNutrientBasis": [
    {
      "value": 57.5,
      "unitCode": "GRM"
    }
  ],
  "sugarsPerNutrientBasis": [
    {
      "value": 56.3,
      "unitCode": "GRM"
    }
  ],
  "proteinPerNutrientBasis": [
    {
      "value": 6.3,
      "unitCode": "GRM"
    }
  ],
  "saltPerNutrientBasis": [
    {
      "value": 0.107,
      "unitCode": "GRM"
    }
  ],
  "targetMarket": [
    {
      "targetMarketCountries": [
        {
          "countryCode": "BE"
        },
        {
          "countryCode": "DE"
        },
        {
          "countryCode": "FR"
        },
        {
          "countryCode": "LU"
        }
      ]
    }
  ],
  "source": "Open Food Facts product 3017620422003 (https://world.openfoodfacts.org/product/3017620422003), © Open Food Facts contributors, Open Database License (ODbL). Only label facts are used: names, brand, net content, allergens, nutrition per 100 g (energy, fat, saturated fat, carbohydrates, sugars, protein, salt) and the countries where the product is recorded as sold (used as target market). Mapped to GS1 Web Vocabulary 1.18, Apache-2.0.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gs1-web-vocabulary/models/FoodBeverageTobaccoProduct/context.jsonld"
  ]
}
```

</details>

#### FoodBeverageTobaccoProduct NGSI-LD normalized Example

Here is an example of a FoodBeverageTobaccoProduct in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:FoodBeverageTobaccoProduct:gtin-03017620422003",
  "type": "FoodBeverageTobaccoProduct",
  "gs1Class": {
    "type": "Property",
    "value": [
      "FoodBeverageTobaccoProduct"
    ]
  },
  "gtin": {
    "type": "Property",
    "value": "03017620422003"
  },
  "productName": {
    "type": "Property",
    "value": {
      "en": "Nutella",
      "fr": "Nutella",
      "it": "Nutella"
    }
  },
  "functionalName": {
    "type": "Property",
    "value": {
      "en": "Hazelnut And Cocoa Spread"
    }
  },
  "brand": {
    "type": "Property",
    "value": {
      "brandName": {
        "en": "Nutella"
      }
    }
  },
  "netContent": {
    "type": "Property",
    "value": {
      "value": 400,
      "unitCode": "GRM"
    }
  },
  "hasAllergen": {
    "type": "Property",
    "value": [
      {
        "allergenType": "gs1:AllergenTypeCode-AM",
        "allergenLevelOfContainmentCode": "gs1:LevelOfContainmentCode-CONTAINS"
      },
      {
        "allergenType": "gs1:AllergenTypeCode-AN",
        "allergenLevelOfContainmentCode": "gs1:LevelOfContainmentCode-CONTAINS"
      },
      {
        "allergenType": "gs1:AllergenTypeCode-AY",
        "allergenLevelOfContainmentCode": "gs1:LevelOfContainmentCode-CONTAINS"
      }
    ]
  },
  "nutrientBasisQuantity": {
    "type": "Property",
    "value": [
      {
        "value": 100,
        "unitCode": "GRM"
      }
    ]
  },
  "nutrientBasisQuantityType": {
    "type": "Property",
    "value": [
      "gs1:NutrientBasisQuantityCode-BY_MEASURE"
    ]
  },
  "energyPerNutrientBasis": {
    "type": "Property",
    "value": [
      {
        "value": 2252,
        "unitCode": "KJO"
      },
      {
        "value": 539,
        "unitCode": "E14"
      }
    ]
  },
  "fatPerNutrientBasis": {
    "type": "Property",
    "value": [
      {
        "value": 30.9,
        "unitCode": "GRM"
      }
    ]
  },
  "saturatedFatPerNutrientBasis": {
    "type": "Property",
    "value": [
      {
        "value": 10.6,
        "unitCode": "GRM"
      }
    ]
  },
  "carbohydratesPerNutrientBasis": {
    "type": "Property",
    "value": [
      {
        "value": 57.5,
        "unitCode": "GRM"
      }
    ]
  },
  "sugarsPerNutrientBasis": {
    "type": "Property",
    "value": [
      {
        "value": 56.3,
        "unitCode": "GRM"
      }
    ]
  },
  "proteinPerNutrientBasis": {
    "type": "Property",
    "value": [
      {
        "value": 6.3,
        "unitCode": "GRM"
      }
    ]
  },
  "saltPerNutrientBasis": {
    "type": "Property",
    "value": [
      {
        "value": 0.107,
        "unitCode": "GRM"
      }
    ]
  },
  "targetMarket": {
    "type": "Property",
    "value": [
      {
        "targetMarketCountries": [
          {
            "countryCode": "BE"
          },
          {
            "countryCode": "DE"
          },
          {
            "countryCode": "FR"
          },
          {
            "countryCode": "LU"
          }
        ]
      }
    ]
  },
  "source": {
    "type": "Property",
    "value": "Open Food Facts product 3017620422003 (https://world.openfoodfacts.org/product/3017620422003), © Open Food Facts contributors, Open Database License (ODbL). Only label facts are used: names, brand, net content, allergens, nutrition per 100 g (energy, fat, saturated fat, carbohydrates, sugars, protein, salt) and the countries where the product is recorded as sold (used as target market). Mapped to GS1 Web Vocabulary 1.18, Apache-2.0."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gs1-web-vocabulary/models/FoodBeverageTobaccoProduct/context.jsonld"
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
