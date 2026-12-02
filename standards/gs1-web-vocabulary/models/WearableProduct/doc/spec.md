<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: WearableProduct
=======================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **Products that are worn on the body. (GS1 Web Vocabulary 1.18 class gs1:WearableProduct, with the properties of its subclasses Clothing, Footwear. Property names verbatim.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'WearableProduct'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `gs1Class[array]`: Not a GS1 term (Smart Data Models addition): the GS1 class of the product, WearableProduct or one of its subclasses (Clothing, Footwear), whose properties are folded into this model. Stands for rdf:type.
- `additionalProductClassification[*]`: Relates to a set of additional product classification details. Model: [https://ref.gs1.org/voc/additionalProductClassification](https://ref.gs1.org/voc/additionalProductClassification)
- `additionalProductDescription[object]`: Additional variants necessary to communicate to the industry to help define the product. Multiple variants can be established for each GTIN for e.g. Style, Colour, and Fragrance. Model: [https://ref.gs1.org/voc/additionalProductDescription](https://ref.gs1.org/voc/additionalProductDescription)
- `additive[*]`: Relates to details about any additives that a product may contain. Model: [https://ref.gs1.org/voc/additive](https://ref.gs1.org/voc/additive)
- `audioFile[*]`: Link to a file containing an audio clip which is relevant to the product. Examples are commercials, or instructional/ how to use audio files. Model: [https://ref.gs1.org/voc/audioFile](https://ref.gs1.org/voc/audioFile)
- `authenticity[*]`: Links to details of covert/overt security markings that may be used to check authenticity of a product instance. Model: [https://ref.gs1.org/voc/authenticity](https://ref.gs1.org/voc/authenticity)
- `awardPrize[*]`: An award or prize given to the product. Model: [https://ref.gs1.org/voc/awardPrize](https://ref.gs1.org/voc/awardPrize)
- `bestBeforeDate[date]`: Best before date on the label or package signifies the end of the period under which the product will retain specific quality attributes or claims even though the product may continue to retain positive quality attributes after this date. Best before date is primarily used for consumer information and may be a regulatory requirement. Model: [https://ref.gs1.org/voc/bestBeforeDate](https://ref.gs1.org/voc/bestBeforeDate)
- `brand[*]`: The brand of the product that appears on the consumer package. Model: [https://ref.gs1.org/voc/brand](https://ref.gs1.org/voc/brand)
- `brandOwner[*]`: The brand owner of the product. The organization that is responsible for allocating the GTIN to the product. Points to Organization entities. Model: [https://ref.gs1.org/voc/brandOwner](https://ref.gs1.org/voc/brandOwner)
- `colourCode[*]`: Relates to a set of details about the colour code for a product. Model: [https://ref.gs1.org/voc/colourCode](https://ref.gs1.org/voc/colourCode)
- `colourDescription[object]`: A description of the colour of an object. Model: [https://ref.gs1.org/voc/colourDescription](https://ref.gs1.org/voc/colourDescription)
- `compulsoryAdditionalInformation[*]`: The legally required/compulsory additional label information as stated on the product packaging or label. Model: [https://ref.gs1.org/voc/compulsoryAdditionalInformation](https://ref.gs1.org/voc/compulsoryAdditionalInformation)
- `consumerHandlingStorage[*]`: Link to a website, file, or image containing the manufacturer's recommendations for how the consumer or end user should store and handle the product. Model: [https://ref.gs1.org/voc/consumerHandlingStorage](https://ref.gs1.org/voc/consumerHandlingStorage)
- `consumerLifestage[*]`: Indicates, with reference to the product branding, labelling or packaging, the descriptive term that is used by the product manufacturer to identify the period or stage in the consumer's life during which the product is considered to be suitable. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/consumerLifestage](https://ref.gs1.org/voc/consumerLifestage)
- `consumerPackageDisclaimer[object]`: Additional information that should be used in advertising and in displaying. Model: [https://ref.gs1.org/voc/consumerPackageDisclaimer](https://ref.gs1.org/voc/consumerPackageDisclaimer)
- `consumerProductVariant[string]`: The consumer product variant may be used to distinguish one variant of a retail consumer trade item from another if the change does not require the allocation of a different Global Trade Item Number (per the GTIN Management Standard), but communication between trading partners is required to support consumers. The brand owner is responsible for assigning the consumer product variant. Model: [https://ref.gs1.org/voc/consumerProductVariant](https://ref.gs1.org/voc/consumerProductVariant)
- `consumerRecyclingInstructions[object]`: Expresses in text the consumer recycling instructions which are normally held on the label or accompanying the product. Instructions may refer to the 'how' the consumer is supposed to sort the product and packaging materials for recycling. Model: [https://ref.gs1.org/voc/consumerRecyclingInstructions](https://ref.gs1.org/voc/consumerRecyclingInstructions)
- `consumerSafetyInformation[object]`: Information on consumer safety regarding the product. Model: [https://ref.gs1.org/voc/consumerSafetyInformation](https://ref.gs1.org/voc/consumerSafetyInformation)
- `consumerSalesCondition[*]`: A code indicating restrictions imposed on the product regarding how it can be sold to the consumer for example Prescription Required. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/consumerSalesCondition](https://ref.gs1.org/voc/consumerSalesCondition)
- `consumerStorageInstructions[object]`: Expresses in text the consumer storage instructions of a product which are normally held on the label or accompanying the product. This information may or may not be labelled on the pack. Model: [https://ref.gs1.org/voc/consumerStorageInstructions](https://ref.gs1.org/voc/consumerStorageInstructions)
- `consumerUsageInstructions[object]`: Free text containing the usage instructions of a product, which are normally held on the label or accompanying the product. This information may or may not be labelled on the pack. Model: [https://ref.gs1.org/voc/consumerUsageInstructions](https://ref.gs1.org/voc/consumerUsageInstructions)
- `countryOfAssembly[*]`: The place where product is assembled. Model: [https://ref.gs1.org/voc/countryOfAssembly](https://ref.gs1.org/voc/countryOfAssembly)
- `countryOfLastProcessing[*]`: The place where the product or ingredient was last processed and tested before importation. Model: [https://ref.gs1.org/voc/countryOfLastProcessing](https://ref.gs1.org/voc/countryOfLastProcessing)
- `countryOfOrigin[*]`: Code indicating the country of origin of the product. Model: [https://ref.gs1.org/voc/countryOfOrigin](https://ref.gs1.org/voc/countryOfOrigin)
- `countryOfOriginStatement[object]`: A description of the geographic area the item may have originated from or has been processed. Model: [https://ref.gs1.org/voc/countryOfOriginStatement](https://ref.gs1.org/voc/countryOfOriginStatement)
- `customerSupportCentre[*]`: The organization which provides product support to the trading partner organization to which merchandise is sold. Points to Organization entities. Model: [https://ref.gs1.org/voc/customerSupportCentre](https://ref.gs1.org/voc/customerSupportCentre)
- `dependentProprietaryProduct[*]`: Dependent products are products which are required to make the current product functional. Points to Product entities. Model: [https://ref.gs1.org/voc/dependentProprietaryProduct](https://ref.gs1.org/voc/dependentProprietaryProduct)
- `descriptiveSize[object]`: An alphanumeric size factor the brand owner wishes to communicate to the consumer. IE Jumbo, Capri, Full Length, Maxi. Model: [https://ref.gs1.org/voc/descriptiveSize](https://ref.gs1.org/voc/descriptiveSize)
- `dueDate[date]`: The date by which an invoice should be paid. This data element represents an attribute of a payment slip reference number, AI (8020), and a Global Location Number (GLN) of the invoicing party. Model: [https://ref.gs1.org/voc/dueDate](https://ref.gs1.org/voc/dueDate)
- `equivalentProduct[*]`: A product which can be substituted for the product based on supplier-defined functional equivalence to the product. Points to Product entities. Model: [https://ref.gs1.org/voc/equivalentProduct](https://ref.gs1.org/voc/equivalentProduct)
- `expirationDate[date]`: The expiration date is the date that determines the limit of consumption or use of a product/coupon. Its meaning is determined based on the trade item context (e.g., for food, the date will indicate the possibility of a direct health risk resulting from use of the product after the date, for pharmaceutical products, it will indicate the possibility of an indirect health risk resulting from the ineffectiveness of the product after the date). It is often referred to as 'use by date' or 'maximum durability date'. Model: [https://ref.gs1.org/voc/expirationDate](https://ref.gs1.org/voc/expirationDate)
- `expirationDateTime[date-time]`: The manufacturer determines the expiration date and time, which is relevant only for short duration and for items that will not be sent on long distances and not outside of the time zone. A typical application of AI (7003) is in hospitals or public pharmacies for special, customised, products which may have a 'life duration' shorter than one single day. The life duration varies according the pharmaceutical substances used in the treatment. The precise expiration date and time is defined at the end of the manufacturing process, and can be barcoded on the product label as an attribute to the item's GTIN. Where there is no business requirement to express the expiration date to the nearest hour (or less), AI (17) Expiration date should be used. Model: [https://ref.gs1.org/voc/expirationDateTime](https://ref.gs1.org/voc/expirationDateTime)
- `firstFreezeDate[date]`: The first freeze date is applicable to products that are frozen directly after slaughtering, harvesting, catching or after initial processing of the product. Examples include fresh meat, meat products or fishery products. The first freeze date is determined by the organisation conducting the freezing. Model: [https://ref.gs1.org/voc/firstFreezeDate](https://ref.gs1.org/voc/firstFreezeDate)
- `functionalName[object]`: Describes use of the product or service by the consumer. Should help clarify the product classification associated with the GTIN. Model: [https://ref.gs1.org/voc/functionalName](https://ref.gs1.org/voc/functionalName)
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
- `hasBatchLotNumber[string]`: The batch or lot number associates an item with information the manufacturer considers relevant for traceability of the trade item to which the element string is applied. The data may refer to the trade item itself or to items contained. The number may be, for example, a production lot number, a shift number, a machine number, a time, or an internal production code. In cases where the same product is manufactured in different locations the brand owner and the manufacturer are responsible for ensuring the non-duplication of batch/lot numbers for a GTIN. For the re-use of batch/lot numbers with a GTIN, sector-specific constraints need to be considered. Model: [https://ref.gs1.org/voc/hasBatchLotNumber](https://ref.gs1.org/voc/hasBatchLotNumber)
- `hasSerialNumber[string]`: A serial number is assigned to an entity for its lifetime. When combined with a GTIN, a serial number uniquely identifies an individual item. The serial number field is alphanumeric and may include all characters contained in figure 7.11-1. The brand owner and the manufacturer are responsible for ensuring the non-duplication of serial numbers for a GTIN. For the re-use of serial numbers with a GTIN, sector-specific constraints need to be considered. Model: [https://ref.gs1.org/voc/hasSerialNumber](https://ref.gs1.org/voc/hasSerialNumber)
- `hasThirdPartyControlledSerialNumber[string]`: This identifier is assigned to an entity for its lifetime. When combined with a GTIN, a TPX uniquely identifies an individual item and forms a unit pack Unique Identifier (upUI) for tobacco traceability per EU 2018/574. The serial number field is alphanumeric and may include all characters contained in figure 7.11-1. The Third Party determines the TPX, but the TPX shall begin with the ID Issuer Unique Identification Code (UIC), followed by GS1 UIC Extension 1, and GS1 UIC Extension 2. Model: [https://ref.gs1.org/voc/hasThirdPartyControlledSerialNumber](https://ref.gs1.org/voc/hasThirdPartyControlledSerialNumber)
- `healthClaimDescription[object]`: A description of health claims according to regulations of the target market. Model: [https://ref.gs1.org/voc/healthClaimDescription](https://ref.gs1.org/voc/healthClaimDescription)
- `image[*]`: Link to a file containing a visual representation of the product. Model: [https://ref.gs1.org/voc/image](https://ref.gs1.org/voc/image)
- `includedAccessories[object]`: Any included object or device not part of the core product itself but which adds to its functionality or use. Model: [https://ref.gs1.org/voc/includedAccessories](https://ref.gs1.org/voc/includedAccessories)
- `inPackageDepth[*]`: The depth of the product in its packaging, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details. Model: [https://ref.gs1.org/voc/inPackageDepth](https://ref.gs1.org/voc/inPackageDepth)
- `inPackageDiameter[*]`: The measurement of the diameter of the product in its package at its largest point. For example, 165 MMT. Model: [https://ref.gs1.org/voc/inPackageDiameter](https://ref.gs1.org/voc/inPackageDiameter)
- `inPackageHeight[*]`: The height of the product in the package, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details. Model: [https://ref.gs1.org/voc/inPackageHeight](https://ref.gs1.org/voc/inPackageHeight)
- `inPackageWidth[*]`: The width of the product in the package, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details. Model: [https://ref.gs1.org/voc/inPackageWidth](https://ref.gs1.org/voc/inPackageWidth)
- `instructionsForUse[*]`: Link to a file containing the Instructions For Use. Model: [https://ref.gs1.org/voc/instructionsForUse](https://ref.gs1.org/voc/instructionsForUse)
- `isPatterned[*]`: The descriptive term that is used by the product manufacturer to identify whether or not the product has a patterned design. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isPatterned](https://ref.gs1.org/voc/isPatterned)
- `isProductRecalled[boolean]`: An indicator for the product to determine if the Manufacturer or Supplier has recalled the product. Model: [https://ref.gs1.org/voc/isProductRecalled](https://ref.gs1.org/voc/isProductRecalled)
- `isThermal[*]`: The descriptive term that is used to identify whether the product is thermal. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isThermal](https://ref.gs1.org/voc/isThermal)
- `isWaterproof[*]`: The descriptive term that is used to identify whether or not the product claims to provide waterproofing to the applied surface. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isWaterproof](https://ref.gs1.org/voc/isWaterproof)
- `isWearableItemDisposable[*]`: Identifies whether or not the product is intended to be disposed of after single use or a limited period of use. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isWearableItemDisposable](https://ref.gs1.org/voc/isWearableItemDisposable)
- `jws[uri]`: A link to a JSON Web Signature. Model: [https://ref.gs1.org/voc/jws](https://ref.gs1.org/voc/jws)
- `manufacturer[*]`: The organization that produces the item. Points to Organization entities. Model: [https://ref.gs1.org/voc/manufacturer](https://ref.gs1.org/voc/manufacturer)
- `manufacturersWarranty[*]`: The warranty associated with the product. Model: [https://ref.gs1.org/voc/manufacturersWarranty](https://ref.gs1.org/voc/manufacturersWarranty)
- `manufacturingPlant[*]`: A physical location consisting of one or more buildings with facilities for manufacturing. Points to Organization entities. Model: [https://ref.gs1.org/voc/manufacturingPlant](https://ref.gs1.org/voc/manufacturingPlant)
- `massPerUnitArea[object]`: The mass per unit area of the item. This can be given using a number of different AI ranges that depend on the units in which the mass and area are measured. Model: [https://ref.gs1.org/voc/massPerUnitArea](https://ref.gs1.org/voc/massPerUnitArea)
  - `unitCode[string]`: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
  - `value[number]`: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
- `netArea[object]`: The net area of the item. This can be given using a number of different AI ranges that depend on the units in which the area is measured. Model: [https://ref.gs1.org/voc/netArea](https://ref.gs1.org/voc/netArea)
  - `unitCode[string]`: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
  - `value[number]`: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
- `netContent[object]`: The quantity of the product contained by a package, usually as claimed on the label. Indicates the net content of the total product. For fixed value products use the value claimed on the package, to avoid variable fill rate issue that arises with some product which are sold by volume or weight, and whose actual content may vary slightly from batch to batch. Model: [https://ref.gs1.org/voc/netContent](https://ref.gs1.org/voc/netContent)
  - `unitCode[string]`: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
  - `value[number]`: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
- `netWeight[object]`: Used to identify the net weight of the product. Net Weight excludes all packaging material, including the packaging material of all lower-level GTINs. Example:11.5 kgm. Model: [https://ref.gs1.org/voc/netWeight](https://ref.gs1.org/voc/netWeight)
  - `unitCode[string]`: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
  - `value[number]`: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
- `organicClaim[*]`: Relates to an organic claim about the product. Model: [https://ref.gs1.org/voc/organicClaim](https://ref.gs1.org/voc/organicClaim)
- `outOfPackageDepth[*]`: The depth of the product out of its packaging, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details. Model: [https://ref.gs1.org/voc/outOfPackageDepth](https://ref.gs1.org/voc/outOfPackageDepth)
- `outOfPackageDiameter[*]`: The measurement of the diameter of the product out of its package at its largest point. For example, 165 MMT. Model: [https://ref.gs1.org/voc/outOfPackageDiameter](https://ref.gs1.org/voc/outOfPackageDiameter)
- `outOfPackageHeight[*]`: The height of the product out of the package, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details. Model: [https://ref.gs1.org/voc/outOfPackageHeight](https://ref.gs1.org/voc/outOfPackageHeight)
- `outOfPackageWidth[*]`: The width of the product out of the package, as measured according to the GS1 Package Measurement Rules. See https://www.gs1.org/package-measurement-rules-implementation-guide for more details. Model: [https://ref.gs1.org/voc/outOfPackageWidth](https://ref.gs1.org/voc/outOfPackageWidth)
- `packaging[*]`: Details on the packaging for a product including type, weight and materials. Model: [https://ref.gs1.org/voc/packaging](https://ref.gs1.org/voc/packaging)
- `packagingDate[date]`: The packaging date is the date when the goods were packed as determined by the packager. The date may refer to the trade item itself or to items contained. Model: [https://ref.gs1.org/voc/packagingDate](https://ref.gs1.org/voc/packagingDate)
- `packagingMarkedLabelAccreditation[*]`: A marking that the product received recognition, endorsement, certification by following guidelines by the label issuing agency. This does not represent claims for regulatory purposes on products such as free from markings. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/packagingMarkedLabelAccreditation](https://ref.gs1.org/voc/packagingMarkedLabelAccreditation)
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
- `provenanceStatement[object]`: Free text description of the region or place the product originates from. This is to be specifically used to specify areas such as cities, mountain ranges, regions. Examples: Made in the Thuringen Mountains, Made in Paris, From the Napa Valley. Model: [https://ref.gs1.org/voc/provenanceStatement](https://ref.gs1.org/voc/provenanceStatement)
- `referencedFile[*]`: Link to a file or website containing additional information on product. Model: [https://ref.gs1.org/voc/referencedFile](https://ref.gs1.org/voc/referencedFile)
- `regulatedProductName[object]`: The prescribed, regulated or generic product name or denomination that describes the true nature of the product. For example for a food product in order to distinguish it from other foods according to country specific regulations. Model: [https://ref.gs1.org/voc/regulatedProductName](https://ref.gs1.org/voc/regulatedProductName)
- `replacedByProduct[*]`: The product which permanently replaces the current product. This product is sent in the record for the original item that is being replaced. Points to Product entities. Model: [https://ref.gs1.org/voc/replacedByProduct](https://ref.gs1.org/voc/replacedByProduct)
- `replacedProduct[*]`: Indicates the product identification of an item that is being permanently replaced by this product. Points to Product entities. Model: [https://ref.gs1.org/voc/replacedProduct](https://ref.gs1.org/voc/replacedProduct)
- `seasonCalendarYear[string]`: The calendar year in which the product is seasonally available. Model: [https://ref.gs1.org/voc/seasonCalendarYear](https://ref.gs1.org/voc/seasonCalendarYear)
- `seasonName[object]`: Element defines the season applicable to the item for example Winter. Model: [https://ref.gs1.org/voc/seasonName](https://ref.gs1.org/voc/seasonName)
- `seasonParameter[*]`: Code indicating the season in which the product is available, e.g. SPRING, WINTER Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/seasonParameter](https://ref.gs1.org/voc/seasonParameter)
- `sellByDate[date]`: The date specified by the manufacturer as the last date the retailer is to offer the product for sale to the consumer. The product should not be merchandised after this date. Model: [https://ref.gs1.org/voc/sellByDate](https://ref.gs1.org/voc/sellByDate)
- `size[*]`: Links a wearable product to one or more groupings of gs1:SizeDetails representing size systems, size groups, size type and size dimensions. Model: [https://ref.gs1.org/voc/size](https://ref.gs1.org/voc/size)
- `sizeCode[*]`: Links a product to one or more groupings of gs1:SizeCodeDetails representing the size value from a specified code list. Model: [https://ref.gs1.org/voc/sizeCode](https://ref.gs1.org/voc/sizeCode)
- `sportingActivityType[*]`: Code indicating the type of sporting activity for which the product is intended to be worn, for example FOOTBALL. Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/sportingActivityType](https://ref.gs1.org/voc/sportingActivityType)
- `styleDescription[object]`: An attribute that classifies products that share many of the same characteristics (attribute values) that does NOT vary by GTIN, and are presented by the supplier as a single merchandise selection for the buyer. Model: [https://ref.gs1.org/voc/styleDescription](https://ref.gs1.org/voc/styleDescription)
- `supplierSpecifiedMinimumConsumerStorageDays[integer]`: Represents the number of days between a product's sell by date and its use by date. Model: [https://ref.gs1.org/voc/supplierSpecifiedMinimumConsumerStorageDays](https://ref.gs1.org/voc/supplierSpecifiedMinimumConsumerStorageDays)
- `targetConsumerAge[string]`: Identifies the target consumer age range for which a product has been designed. Model: [https://ref.gs1.org/voc/targetConsumerAge](https://ref.gs1.org/voc/targetConsumerAge)
- `targetConsumerGender[*]`: Identifies the target consumer gender for which a product has been designed for example MALE Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/targetConsumerGender](https://ref.gs1.org/voc/targetConsumerGender)
- `targetMarket[*]`: Relates to a set of target market details (product release date and associated countries). Model: [https://ref.gs1.org/voc/targetMarket](https://ref.gs1.org/voc/targetMarket)
- `textileMaterialContent[object]`: A description of the material composition used in conjunction with the material percentage. Model: [https://ref.gs1.org/voc/textileMaterialContent](https://ref.gs1.org/voc/textileMaterialContent)
- `variantDescription[object]`: Free text field used to identify the variant of the product. Variants are the distinguishing characteristics that differentiate products with the same brand and size including such things as the particular flavour, fragrance, taste. Model: [https://ref.gs1.org/voc/variantDescription](https://ref.gs1.org/voc/variantDescription)
- `warningCopyDescription[object]`: Warning information is additional information that outlines special requirements, warning and caution information printed on the package. Model: [https://ref.gs1.org/voc/warningCopyDescription](https://ref.gs1.org/voc/warningCopyDescription)
- `clothingCut[object]`: Supplemental information to indicate the clothing cut or silhouette make of the garment. For example, silhouette details for a pair of jeans such as boot cut, or loose fit, comfort fit. Defined for the GS1 subclass Clothing (use with gs1Class Clothing). Model: [https://ref.gs1.org/voc/clothingCut](https://ref.gs1.org/voc/clothingCut)
- `collarType[object]`: A free text description of the type of collar on the garment. Defined for the GS1 subclass Clothing (use with gs1Class Clothing). Model: [https://ref.gs1.org/voc/collarType](https://ref.gs1.org/voc/collarType)
- `isMaternity[*]`: Indicates, with reference to the product branding, labelling or packaging, the descriptive term that is used by the product manufacturer to identify if the product is intended as maternity wear. Defined for the GS1 subclass Clothing (use with gs1Class Clothing). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/isMaternity](https://ref.gs1.org/voc/isMaternity)
- `textileMaterial[*]`: One or more links to information about the materials used in a wearable product. Defined for the GS1 subclass Clothing (use with gs1Class Clothing). Model: [https://ref.gs1.org/voc/textileMaterial](https://ref.gs1.org/voc/textileMaterial)
- `footwearFasteningType[*]`: Something that mechanically joins or affixes two or more parts together in a footwear product for example a shoe lace. Defined for the GS1 subclass Footwear (use with gs1Class Footwear). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/footwearFasteningType](https://ref.gs1.org/voc/footwearFasteningType)
- `footwearUpperType[*]`: The descriptive term that is used by the product manufacturer to identify whether the footwear upper is open or closed. Otherwise known as Open or Closed Upper. Defined for the GS1 subclass Footwear (use with gs1Class Footwear). Values are GS1 code-list members as compact IRIs (gs1:&lt;Code&gt;); deprecated codes are left out. Model: [https://ref.gs1.org/voc/footwearUpperType](https://ref.gs1.org/voc/footwearUpperType)
- `upperMaterialType[*]`: The material(s) used for the upper part of the footwear product. The upper is the part of a shoe, boot, slipper or other item of footwear that is above the sole. Defined for the GS1 subclass Footwear (use with gs1Class Footwear). Model: [https://ref.gs1.org/voc/upperMaterialType](https://ref.gs1.org/voc/upperMaterialType)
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
WearableProduct:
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
      - WearableProduct
      description: NGSI-LD Entity type. It must be equal to 'WearableProduct'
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
        - WearableProduct
        - Clothing
        - Footwear
      description: 'Not a GS1 term (Smart Data Models addition): the GS1 class of the product, WearableProduct or one of its subclasses (Clothing, Footwear), whose properties are folded into this model. Stands for rdf:type.'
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
    consumerLifestage:
      anyOf:
      - type: string
        enum:
        - gs1:ConsumerLifestageCode-ADULT
        - gs1:ConsumerLifestageCode-ALL_AGES
        - gs1:ConsumerLifestageCode-BABY_INFANT
        - gs1:ConsumerLifestageCode-CHILD_1_To_2_YEARS
        - gs1:ConsumerLifestageCode-CHILD_2_YEARS_ONWARDS
        - gs1:ConsumerLifestageCode-UNCLASSIFIED
        - gs1:ConsumerLifestageCode-UNIDENTIFIED
        description: 'GS1 code list ConsumerLifestageCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:ConsumerLifestageCode-ADULT
          - gs1:ConsumerLifestageCode-ALL_AGES
          - gs1:ConsumerLifestageCode-BABY_INFANT
          - gs1:ConsumerLifestageCode-CHILD_1_To_2_YEARS
          - gs1:ConsumerLifestageCode-CHILD_2_YEARS_ONWARDS
          - gs1:ConsumerLifestageCode-UNCLASSIFIED
          - gs1:ConsumerLifestageCode-UNIDENTIFIED
          description: 'GS1 code list ConsumerLifestageCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Indicates, with reference to the product branding, labelling or packaging, the descriptive term that is used by the product manufacturer to identify the period or stage in the consumer's life during which the product is considered to be suitable. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/consumerLifestage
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
    dueDate:
      type: string
      format: date
      description: The date by which an invoice should be paid. This data element represents an attribute of a payment slip reference number, AI (8020), and a Global Location Number (GLN) of the invoicing party.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/dueDate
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
    firstFreezeDate:
      type: string
      format: date
      description: The first freeze date is applicable to products that are frozen directly after slaughtering, harvesting, catching or after initial processing of the product. Examples include fresh meat, meat products or fishery products. The first freeze date is determined by the organisation conducting the freezing.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/firstFreezeDate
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
    isPatterned:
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
      description: The descriptive term that is used by the product manufacturer to identify whether or not the product has a patterned design. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isPatterned
    isProductRecalled:
      type: boolean
      description: An indicator for the product to determine if the Manufacturer or Supplier has recalled the product.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isProductRecalled
    isThermal:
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
      description: The descriptive term that is used to identify whether the product is thermal. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isThermal
    isWaterproof:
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
      description: The descriptive term that is used to identify whether or not the product claims to provide waterproofing to the applied surface. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isWaterproof
    isWearableItemDisposable:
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
      description: Identifies whether or not the product is intended to be disposed of after single use or a limited period of use. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isWearableItemDisposable
    jws:
      type: string
      format: uri
      description: A link to a JSON Web Signature
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/jws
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
    seasonCalendarYear:
      type: string
      pattern: ^[0-9]{4}$
      description: The calendar year in which the product is seasonally available.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/seasonCalendarYear
    seasonName:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Element defines the season applicable to the item for example Winter.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/seasonName
    seasonParameter:
      anyOf:
      - type: string
        enum:
        - gs1:SeasonParameterCode-ALL_YEAR
        - gs1:SeasonParameterCode-AUTUMN
        - gs1:SeasonParameterCode-AUTUMN_WINTER
        - gs1:SeasonParameterCode-SPRING
        - gs1:SeasonParameterCode-SPRING_SUMMER
        - gs1:SeasonParameterCode-SUMMER
        - gs1:SeasonParameterCode-WINTER
        description: 'GS1 code list SeasonParameterCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:SeasonParameterCode-ALL_YEAR
          - gs1:SeasonParameterCode-AUTUMN
          - gs1:SeasonParameterCode-AUTUMN_WINTER
          - gs1:SeasonParameterCode-SPRING
          - gs1:SeasonParameterCode-SPRING_SUMMER
          - gs1:SeasonParameterCode-SUMMER
          - gs1:SeasonParameterCode-WINTER
          description: 'GS1 code list SeasonParameterCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Code indicating the season in which the product is available, e.g. SPRING, WINTER Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/seasonParameter
    sellByDate:
      type: string
      format: date
      description: The date specified by the manufacturer as the last date the retailer is to offer the product for sale to the consumer. The product should not be merchandised after this date.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/sellByDate
    size:
      anyOf:
      - sizeDimension:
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
          description: The numerical size measurement relating to the size type.
        sizeGroup:
          anyOf:
          - type: string
            enum:
            - gs1:SizeGroupCode-BOYS
            - gs1:SizeGroupCode-GIRLS
            - gs1:SizeGroupCode-INFANTS
            - gs1:SizeGroupCode-JUNIORS
            - gs1:SizeGroupCode-MATERNITY
            - gs1:SizeGroupCode-MENS
            - gs1:SizeGroupCode-MENS_TALL
            - gs1:SizeGroupCode-MISSES
            - gs1:SizeGroupCode-PETITE
            - gs1:SizeGroupCode-WOMENS
            - gs1:SizeGroupCode-WOMENS_TALL
            description: 'GS1 code list SizeGroupCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:SizeGroupCode-BOYS
              - gs1:SizeGroupCode-GIRLS
              - gs1:SizeGroupCode-INFANTS
              - gs1:SizeGroupCode-JUNIORS
              - gs1:SizeGroupCode-MATERNITY
              - gs1:SizeGroupCode-MENS
              - gs1:SizeGroupCode-MENS_TALL
              - gs1:SizeGroupCode-MISSES
              - gs1:SizeGroupCode-PETITE
              - gs1:SizeGroupCode-WOMENS
              - gs1:SizeGroupCode-WOMENS_TALL
              description: 'GS1 code list SizeGroupCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: Code indicating the type of size that is necessary to uniquely specify the size of the item, for example, BOYS.
        sizeSystem:
          anyOf:
          - type: string
            enum:
            - gs1:SizeSystemCode-AUSTRALIA
            - gs1:SizeSystemCode-CONTINENTAL
            - gs1:SizeSystemCode-EUROPE
            - gs1:SizeSystemCode-JAPAN
            - gs1:SizeSystemCode-MEXICO
            - gs1:SizeSystemCode-UK
            - gs1:SizeSystemCode-US
            description: 'GS1 code list SizeSystemCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:SizeSystemCode-AUSTRALIA
              - gs1:SizeSystemCode-CONTINENTAL
              - gs1:SizeSystemCode-EUROPE
              - gs1:SizeSystemCode-JAPAN
              - gs1:SizeSystemCode-MEXICO
              - gs1:SizeSystemCode-UK
              - gs1:SizeSystemCode-US
              description: 'GS1 code list SizeSystemCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: The system that is being used to define the size for example EUROPE. Size system is used in conjunction with size group to define the size dimension.
        sizeType:
          anyOf:
          - type: string
            enum:
            - gs1:SizeTypeCode-BACK
            - gs1:SizeTypeCode-CHEST_BUST
            - gs1:SizeTypeCode-COLLAR
            - gs1:SizeTypeCode-CUP
            - gs1:SizeTypeCode-HIPS
            - gs1:SizeTypeCode-INSEAM
            - gs1:SizeTypeCode-LENGTH
            - gs1:SizeTypeCode-ONE_DIMENSION
            - gs1:SizeTypeCode-OUTSIDE_LEG
            - gs1:SizeTypeCode-SLEEVE
            - gs1:SizeTypeCode-WAIST
            - gs1:SizeTypeCode-WIDTH
            description: 'GS1 code list SizeTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          - type: array
            items:
              type: string
              enum:
              - gs1:SizeTypeCode-BACK
              - gs1:SizeTypeCode-CHEST_BUST
              - gs1:SizeTypeCode-COLLAR
              - gs1:SizeTypeCode-CUP
              - gs1:SizeTypeCode-HIPS
              - gs1:SizeTypeCode-INSEAM
              - gs1:SizeTypeCode-LENGTH
              - gs1:SizeTypeCode-ONE_DIMENSION
              - gs1:SizeTypeCode-OUTSIDE_LEG
              - gs1:SizeTypeCode-SLEEVE
              - gs1:SizeTypeCode-WAIST
              - gs1:SizeTypeCode-WIDTH
              description: 'GS1 code list SizeTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
          description: The type of size dimension being specified for example SLEEVE.
      - type: array
        items:
          type: object
          description: GS1 SizeDetails.
          properties:
            sizeDimension:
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
              description: The numerical size measurement relating to the size type.
            sizeGroup:
              anyOf:
              - type: string
                enum:
                - gs1:SizeGroupCode-BOYS
                - gs1:SizeGroupCode-GIRLS
                - gs1:SizeGroupCode-INFANTS
                - gs1:SizeGroupCode-JUNIORS
                - gs1:SizeGroupCode-MATERNITY
                - gs1:SizeGroupCode-MENS
                - gs1:SizeGroupCode-MENS_TALL
                - gs1:SizeGroupCode-MISSES
                - gs1:SizeGroupCode-PETITE
                - gs1:SizeGroupCode-WOMENS
                - gs1:SizeGroupCode-WOMENS_TALL
                description: 'GS1 code list SizeGroupCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:SizeGroupCode-BOYS
                  - gs1:SizeGroupCode-GIRLS
                  - gs1:SizeGroupCode-INFANTS
                  - gs1:SizeGroupCode-JUNIORS
                  - gs1:SizeGroupCode-MATERNITY
                  - gs1:SizeGroupCode-MENS
                  - gs1:SizeGroupCode-MENS_TALL
                  - gs1:SizeGroupCode-MISSES
                  - gs1:SizeGroupCode-PETITE
                  - gs1:SizeGroupCode-WOMENS
                  - gs1:SizeGroupCode-WOMENS_TALL
                  description: 'GS1 code list SizeGroupCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: Code indicating the type of size that is necessary to uniquely specify the size of the item, for example, BOYS.
            sizeSystem:
              anyOf:
              - type: string
                enum:
                - gs1:SizeSystemCode-AUSTRALIA
                - gs1:SizeSystemCode-CONTINENTAL
                - gs1:SizeSystemCode-EUROPE
                - gs1:SizeSystemCode-JAPAN
                - gs1:SizeSystemCode-MEXICO
                - gs1:SizeSystemCode-UK
                - gs1:SizeSystemCode-US
                description: 'GS1 code list SizeSystemCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:SizeSystemCode-AUSTRALIA
                  - gs1:SizeSystemCode-CONTINENTAL
                  - gs1:SizeSystemCode-EUROPE
                  - gs1:SizeSystemCode-JAPAN
                  - gs1:SizeSystemCode-MEXICO
                  - gs1:SizeSystemCode-UK
                  - gs1:SizeSystemCode-US
                  description: 'GS1 code list SizeSystemCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: The system that is being used to define the size for example EUROPE. Size system is used in conjunction with size group to define the size dimension.
            sizeType:
              anyOf:
              - type: string
                enum:
                - gs1:SizeTypeCode-BACK
                - gs1:SizeTypeCode-CHEST_BUST
                - gs1:SizeTypeCode-COLLAR
                - gs1:SizeTypeCode-CUP
                - gs1:SizeTypeCode-HIPS
                - gs1:SizeTypeCode-INSEAM
                - gs1:SizeTypeCode-LENGTH
                - gs1:SizeTypeCode-ONE_DIMENSION
                - gs1:SizeTypeCode-OUTSIDE_LEG
                - gs1:SizeTypeCode-SLEEVE
                - gs1:SizeTypeCode-WAIST
                - gs1:SizeTypeCode-WIDTH
                description: 'GS1 code list SizeTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              - type: array
                items:
                  type: string
                  enum:
                  - gs1:SizeTypeCode-BACK
                  - gs1:SizeTypeCode-CHEST_BUST
                  - gs1:SizeTypeCode-COLLAR
                  - gs1:SizeTypeCode-CUP
                  - gs1:SizeTypeCode-HIPS
                  - gs1:SizeTypeCode-INSEAM
                  - gs1:SizeTypeCode-LENGTH
                  - gs1:SizeTypeCode-ONE_DIMENSION
                  - gs1:SizeTypeCode-OUTSIDE_LEG
                  - gs1:SizeTypeCode-SLEEVE
                  - gs1:SizeTypeCode-WAIST
                  - gs1:SizeTypeCode-WIDTH
                  description: 'GS1 code list SizeTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
              description: The type of size dimension being specified for example SLEEVE.
      description: Links a wearable product to one or more groupings of gs1:SizeDetails representing size systems, size groups, size type and size dimensions.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/size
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
    sportingActivityType:
      anyOf:
      - type: string
        enum:
        - gs1:SportingActivityTypeCode-AMERICAN_FOOTBALL
        - gs1:SportingActivityTypeCode-ARCHERY
        - gs1:SportingActivityTypeCode-BADMINTON
        - gs1:SportingActivityTypeCode-BASEBALL
        - gs1:SportingActivityTypeCode-BASKETBALL
        - gs1:SportingActivityTypeCode-BOXING
        - gs1:SportingActivityTypeCode-CLIMBING
        - gs1:SportingActivityTypeCode-CRICKET
        - gs1:SportingActivityTypeCode-CYCLING
        - gs1:SportingActivityTypeCode-DIVING
        - gs1:SportingActivityTypeCode-EQUESTRIAN
        - gs1:SportingActivityTypeCode-FENCING
        - gs1:SportingActivityTypeCode-FISHING
        - gs1:SportingActivityTypeCode-FOOTBALL
        - gs1:SportingActivityTypeCode-GOLF
        - gs1:SportingActivityTypeCode-GYMNASTICS
        - gs1:SportingActivityTypeCode-HOCKEY
        - gs1:SportingActivityTypeCode-ICE_HOCKEY
        - gs1:SportingActivityTypeCode-ICE_SKATING
        - gs1:SportingActivityTypeCode-MOTOR_CYCLING
        - gs1:SportingActivityTypeCode-RUGBY
        - gs1:SportingActivityTypeCode-RUNNING
        - gs1:SportingActivityTypeCode-SKIING
        - gs1:SportingActivityTypeCode-SQUASH
        - gs1:SportingActivityTypeCode-SURFING
        - gs1:SportingActivityTypeCode-SWIMMING
        - gs1:SportingActivityTypeCode-TENNIS
        - gs1:SportingActivityTypeCode-UNCLASSIFIED
        - gs1:SportingActivityTypeCode-UNIDENTIFIED
        description: 'GS1 code list SportingActivityTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:SportingActivityTypeCode-AMERICAN_FOOTBALL
          - gs1:SportingActivityTypeCode-ARCHERY
          - gs1:SportingActivityTypeCode-BADMINTON
          - gs1:SportingActivityTypeCode-BASEBALL
          - gs1:SportingActivityTypeCode-BASKETBALL
          - gs1:SportingActivityTypeCode-BOXING
          - gs1:SportingActivityTypeCode-CLIMBING
          - gs1:SportingActivityTypeCode-CRICKET
          - gs1:SportingActivityTypeCode-CYCLING
          - gs1:SportingActivityTypeCode-DIVING
          - gs1:SportingActivityTypeCode-EQUESTRIAN
          - gs1:SportingActivityTypeCode-FENCING
          - gs1:SportingActivityTypeCode-FISHING
          - gs1:SportingActivityTypeCode-FOOTBALL
          - gs1:SportingActivityTypeCode-GOLF
          - gs1:SportingActivityTypeCode-GYMNASTICS
          - gs1:SportingActivityTypeCode-HOCKEY
          - gs1:SportingActivityTypeCode-ICE_HOCKEY
          - gs1:SportingActivityTypeCode-ICE_SKATING
          - gs1:SportingActivityTypeCode-MOTOR_CYCLING
          - gs1:SportingActivityTypeCode-RUGBY
          - gs1:SportingActivityTypeCode-RUNNING
          - gs1:SportingActivityTypeCode-SKIING
          - gs1:SportingActivityTypeCode-SQUASH
          - gs1:SportingActivityTypeCode-SURFING
          - gs1:SportingActivityTypeCode-SWIMMING
          - gs1:SportingActivityTypeCode-TENNIS
          - gs1:SportingActivityTypeCode-UNCLASSIFIED
          - gs1:SportingActivityTypeCode-UNIDENTIFIED
          description: 'GS1 code list SportingActivityTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Code indicating the type of sporting activity for which the product is intended to be worn, for example FOOTBALL. Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/sportingActivityType
    styleDescription:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: An attribute that classifies products that share many of the same characteristics (attribute values) that does NOT vary by GTIN, and are presented by the supplier as a single merchandise selection for the buyer.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/styleDescription
    supplierSpecifiedMinimumConsumerStorageDays:
      type: integer
      description: Represents the number of days between a product's sell by date and its use by date.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/supplierSpecifiedMinimumConsumerStorageDays
    targetConsumerAge:
      type: string
      description: Identifies the target consumer age range for which a product has been designed.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/targetConsumerAge
    targetConsumerGender:
      anyOf:
      - type: string
        enum:
        - gs1:TargetConsumerGenderCode-FEMALE
        - gs1:TargetConsumerGenderCode-MALE
        - gs1:TargetConsumerGenderCode-UNISEX
        description: 'GS1 code list TargetConsumerGenderCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:TargetConsumerGenderCode-FEMALE
          - gs1:TargetConsumerGenderCode-MALE
          - gs1:TargetConsumerGenderCode-UNISEX
          description: 'GS1 code list TargetConsumerGenderCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Identifies the target consumer gender for which a product has been designed for example MALE Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/targetConsumerGender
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
    textileMaterialContent:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: A description of the material composition used in conjunction with the material percentage.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/textileMaterialContent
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
    clothingCut:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: Supplemental information to indicate the clothing cut or silhouette make of the garment. For example, silhouette details for a pair of jeans such as boot cut, or loose fit, comfort fit. Defined for the GS1 subclass Clothing (use with gs1Class Clothing).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/clothingCut
    collarType:
      type: object
      additionalProperties:
        anyOf:
        - type: string
        - type: array
          items:
            type: string
      description: A free text description of the type of collar on the garment. Defined for the GS1 subclass Clothing (use with gs1Class Clothing).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/collarType
    isMaternity:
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
      description: Indicates, with reference to the product branding, labelling or packaging, the descriptive term that is used by the product manufacturer to identify if the product is intended as maternity wear. Defined for the GS1 subclass Clothing (use with gs1Class Clothing). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/isMaternity
    textileMaterial:
      anyOf:
      - textileMaterialDescription:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: This provides a name or brief description of one material contained within the product, for example Rayon.
        textileMaterialPercentage:
          type: number
          description: Corresponding net weight percentage of the product material specified via gs1:textileMaterialDescription, e.g. 70.
        textileMaterialThreadCount:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: The quality of material (fabric) of a product based on the total number of vertical and horizontal threads in one square inch.
        textileMaterialWeight:
          type: object
          description: The measured weight of the material expressed in ounces per square yard or grams per square meter.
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
          description: GS1 TextileMaterialDetails.
          properties:
            textileMaterialDescription:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: This provides a name or brief description of one material contained within the product, for example Rayon.
            textileMaterialPercentage:
              type: number
              description: Corresponding net weight percentage of the product material specified via gs1:textileMaterialDescription, e.g. 70.
            textileMaterialThreadCount:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: The quality of material (fabric) of a product based on the total number of vertical and horizontal threads in one square inch.
            textileMaterialWeight:
              type: object
              description: The measured weight of the material expressed in ounces per square yard or grams per square meter.
              properties:
                unitCode:
                  type: string
                  description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                value:
                  type: number
                  description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: One or more links to information about the materials used in a wearable product. Defined for the GS1 subclass Clothing (use with gs1Class Clothing).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/textileMaterial
    footwearFasteningType:
      anyOf:
      - type: string
        enum:
        - gs1:FootwearFasteningTypeCode-MULTIPLE_FASTENING
        - gs1:FootwearFasteningTypeCode-SHOE_LACE
        - gs1:FootwearFasteningTypeCode-SLIP_ON_WITHOUT_ELASTIC
        - gs1:FootwearFasteningTypeCode-SLIP_ON_WITH_ELASTIC
        - gs1:FootwearFasteningTypeCode-STRAP
        - gs1:FootwearFasteningTypeCode-UNCLASSIFIED
        - gs1:FootwearFasteningTypeCode-UNIDENTIFIED
        - gs1:FootwearFasteningTypeCode-VELCRO
        description: 'GS1 code list FootwearFasteningTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:FootwearFasteningTypeCode-MULTIPLE_FASTENING
          - gs1:FootwearFasteningTypeCode-SHOE_LACE
          - gs1:FootwearFasteningTypeCode-SLIP_ON_WITHOUT_ELASTIC
          - gs1:FootwearFasteningTypeCode-SLIP_ON_WITH_ELASTIC
          - gs1:FootwearFasteningTypeCode-STRAP
          - gs1:FootwearFasteningTypeCode-UNCLASSIFIED
          - gs1:FootwearFasteningTypeCode-UNIDENTIFIED
          - gs1:FootwearFasteningTypeCode-VELCRO
          description: 'GS1 code list FootwearFasteningTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: Something that mechanically joins or affixes two or more parts together in a footwear product for example a shoe lace. Defined for the GS1 subclass Footwear (use with gs1Class Footwear). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/footwearFasteningType
    footwearUpperType:
      anyOf:
      - type: string
        enum:
        - gs1:UpperTypeCode-CLOSED_TOE_CLOSED_BACK_OPEN_INSTEP
        - gs1:UpperTypeCode-CLOSED_TOE_OPEN_BACK
        - gs1:UpperTypeCode-CLOSED_TOE_STRAP_BACK
        - gs1:UpperTypeCode-FULLY_CLOSED
        - gs1:UpperTypeCode-OPEN_TOE_FULLY_CLOSED_BACK
        - gs1:UpperTypeCode-OPEN_TOE_OPEN_BACK
        - gs1:UpperTypeCode-OPEN_TOE_STRAP_BACK
        - gs1:UpperTypeCode-UNCLASSIFIED
        description: 'GS1 code list UpperTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      - type: array
        items:
          type: string
          enum:
          - gs1:UpperTypeCode-CLOSED_TOE_CLOSED_BACK_OPEN_INSTEP
          - gs1:UpperTypeCode-CLOSED_TOE_OPEN_BACK
          - gs1:UpperTypeCode-CLOSED_TOE_STRAP_BACK
          - gs1:UpperTypeCode-FULLY_CLOSED
          - gs1:UpperTypeCode-OPEN_TOE_FULLY_CLOSED_BACK
          - gs1:UpperTypeCode-OPEN_TOE_OPEN_BACK
          - gs1:UpperTypeCode-OPEN_TOE_STRAP_BACK
          - gs1:UpperTypeCode-UNCLASSIFIED
          description: 'GS1 code list UpperTypeCode: members as compact IRIs gs1:<Code> (deprecated codes left out).'
      description: The descriptive term that is used by the product manufacturer to identify whether the footwear upper is open or closed. Otherwise known as Open or Closed Upper. Defined for the GS1 subclass Footwear (use with gs1Class Footwear). Values are GS1 code-list members as compact IRIs (gs1:<Code>); deprecated codes are left out.
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/footwearUpperType
    upperMaterialType:
      anyOf:
      - textileMaterialDescription:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: This provides a name or brief description of one material contained within the product, for example Rayon.
        textileMaterialPercentage:
          type: number
          description: Corresponding net weight percentage of the product material specified via gs1:textileMaterialDescription, e.g. 70.
        textileMaterialThreadCount:
          type: object
          additionalProperties:
            anyOf:
            - type: string
            - type: array
              items:
                type: string
          description: The quality of material (fabric) of a product based on the total number of vertical and horizontal threads in one square inch.
        textileMaterialWeight:
          type: object
          description: The measured weight of the material expressed in ounces per square yard or grams per square meter.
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
          description: GS1 TextileMaterialDetails.
          properties:
            textileMaterialDescription:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: This provides a name or brief description of one material contained within the product, for example Rayon.
            textileMaterialPercentage:
              type: number
              description: Corresponding net weight percentage of the product material specified via gs1:textileMaterialDescription, e.g. 70.
            textileMaterialThreadCount:
              type: object
              additionalProperties:
                anyOf:
                - type: string
                - type: array
                  items:
                    type: string
              description: The quality of material (fabric) of a product based on the total number of vertical and horizontal threads in one square inch.
            textileMaterialWeight:
              type: object
              description: The measured weight of the material expressed in ounces per square yard or grams per square meter.
              properties:
                unitCode:
                  type: string
                  description: A string value indicating a Measurement Unit from UN/ECE Recommendation 20, Units of Measure used in International Trade e.g. GRM = gram - see http://www.unece.org/fileadmin/DAM/cefact/recommendations/rec20/rec20_rev3_Annex3e.pdf
                value:
                  type: number
                  description: A floating-point numeric value that is qualified by the corresponding measurement unit code - see gs1:unitCode
      description: The material(s) used for the upper part of the footwear product. The upper is the part of a shoe, boot, slipper or other item of footwear that is above the sole. Defined for the GS1 subclass Footwear (use with gs1Class Footwear).
      x-ngsi:
        type: Property
        model: https://ref.gs1.org/voc/upperMaterialType
  type: object
  description: Products that are worn on the body. (GS1 Web Vocabulary 1.18 class gs1:WearableProduct, with the properties of its subclasses Clothing, Footwear. Property names verbatim.)
  required:
  - id
  - type
  - gs1Class
  x-version: 0.0.1
  x-model-tags: GS1,GS1WebVocabulary,Retail,ProductData
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gs1-web-vocabulary/models/WearableProduct/schema.json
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

#### WearableProduct NGSI-v2 key-values Example

Here is an example of a WearableProduct in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WearableProduct:gtin-09501101530010",
  "type": "WearableProduct",
  "gs1Class": [
    "Footwear"
  ],
  "gtin": "09501101530010",
  "productName": {
    "en": "Trail running shoe, size EU 42"
  },
  "brand": {
    "brandName": {
      "en": "Examplo"
    }
  },
  "sportingActivityType": [
    "gs1:SportingActivityTypeCode-RUNNING"
  ],
  "targetConsumerGender": [
    "gs1:TargetConsumerGenderCode-UNISEX"
  ],
  "consumerLifestage": [
    "gs1:ConsumerLifestageCode-ADULT"
  ],
  "footwearFasteningType": [
    "gs1:FootwearFasteningTypeCode-SHOE_LACE"
  ],
  "footwearUpperType": [
    "gs1:UpperTypeCode-FULLY_CLOSED"
  ],
  "isWaterproof": [
    "gs1:NonbinaryLogicCode-TRUE"
  ],
  "seasonCalendarYear": "2026",
  "seasonName": {
    "en": "Autumn/Winter"
  },
  "source": "Synthetic example. GTINs and GLNs use the GS1 prefix 950 reserved for GS1 demonstrations; organization and store are fictitious. Vocabulary: GS1 Web Vocabulary 1.18, Apache-2.0."
}
```

</details>

#### WearableProduct NGSI-v2 normalized Example

Here is an example of a WearableProduct in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WearableProduct:gtin-09501101530010",
  "type": "WearableProduct",
  "gs1Class": {
    "type": "StructuredValue",
    "value": [
      "Footwear"
    ]
  },
  "gtin": {
    "type": "Text",
    "value": "09501101530010"
  },
  "productName": {
    "type": "StructuredValue",
    "value": {
      "en": "Trail running shoe, size EU 42"
    }
  },
  "brand": {
    "type": "StructuredValue",
    "value": {
      "brandName": {
        "en": "Examplo"
      }
    }
  },
  "sportingActivityType": {
    "type": "StructuredValue",
    "value": [
      "gs1:SportingActivityTypeCode-RUNNING"
    ]
  },
  "targetConsumerGender": {
    "type": "StructuredValue",
    "value": [
      "gs1:TargetConsumerGenderCode-UNISEX"
    ]
  },
  "consumerLifestage": {
    "type": "StructuredValue",
    "value": [
      "gs1:ConsumerLifestageCode-ADULT"
    ]
  },
  "footwearFasteningType": {
    "type": "StructuredValue",
    "value": [
      "gs1:FootwearFasteningTypeCode-SHOE_LACE"
    ]
  },
  "footwearUpperType": {
    "type": "StructuredValue",
    "value": [
      "gs1:UpperTypeCode-FULLY_CLOSED"
    ]
  },
  "isWaterproof": {
    "type": "StructuredValue",
    "value": [
      "gs1:NonbinaryLogicCode-TRUE"
    ]
  },
  "seasonCalendarYear": {
    "type": "Text",
    "value": "2026"
  },
  "seasonName": {
    "type": "StructuredValue",
    "value": {
      "en": "Autumn/Winter"
    }
  },
  "source": {
    "type": "Text",
    "value": "Synthetic example. GTINs and GLNs use the GS1 prefix 950 reserved for GS1 demonstrations; organization and store are fictitious. Vocabulary: GS1 Web Vocabulary 1.18, Apache-2.0."
  }
}
```

</details>

#### WearableProduct NGSI-LD key-values Example

Here is an example of a WearableProduct in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WearableProduct:gtin-09501101530010",
  "type": "WearableProduct",
  "gs1Class": [
    "Footwear"
  ],
  "gtin": "09501101530010",
  "productName": {
    "en": "Trail running shoe, size EU 42"
  },
  "brand": {
    "brandName": {
      "en": "Examplo"
    }
  },
  "sportingActivityType": [
    "gs1:SportingActivityTypeCode-RUNNING"
  ],
  "targetConsumerGender": [
    "gs1:TargetConsumerGenderCode-UNISEX"
  ],
  "consumerLifestage": [
    "gs1:ConsumerLifestageCode-ADULT"
  ],
  "footwearFasteningType": [
    "gs1:FootwearFasteningTypeCode-SHOE_LACE"
  ],
  "footwearUpperType": [
    "gs1:UpperTypeCode-FULLY_CLOSED"
  ],
  "isWaterproof": [
    "gs1:NonbinaryLogicCode-TRUE"
  ],
  "seasonCalendarYear": "2026",
  "seasonName": {
    "en": "Autumn/Winter"
  },
  "source": "Synthetic example. GTINs and GLNs use the GS1 prefix 950 reserved for GS1 demonstrations; organization and store are fictitious. Vocabulary: GS1 Web Vocabulary 1.18, Apache-2.0.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gs1-web-vocabulary/models/WearableProduct/context.jsonld"
  ]
}
```

</details>

#### WearableProduct NGSI-LD normalized Example

Here is an example of a WearableProduct in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WearableProduct:gtin-09501101530010",
  "type": "WearableProduct",
  "gs1Class": {
    "type": "Property",
    "value": [
      "Footwear"
    ]
  },
  "gtin": {
    "type": "Property",
    "value": "09501101530010"
  },
  "productName": {
    "type": "Property",
    "value": {
      "en": "Trail running shoe, size EU 42"
    }
  },
  "brand": {
    "type": "Property",
    "value": {
      "brandName": {
        "en": "Examplo"
      }
    }
  },
  "sportingActivityType": {
    "type": "Property",
    "value": [
      "gs1:SportingActivityTypeCode-RUNNING"
    ]
  },
  "targetConsumerGender": {
    "type": "Property",
    "value": [
      "gs1:TargetConsumerGenderCode-UNISEX"
    ]
  },
  "consumerLifestage": {
    "type": "Property",
    "value": [
      "gs1:ConsumerLifestageCode-ADULT"
    ]
  },
  "footwearFasteningType": {
    "type": "Property",
    "value": [
      "gs1:FootwearFasteningTypeCode-SHOE_LACE"
    ]
  },
  "footwearUpperType": {
    "type": "Property",
    "value": [
      "gs1:UpperTypeCode-FULLY_CLOSED"
    ]
  },
  "isWaterproof": {
    "type": "Property",
    "value": [
      "gs1:NonbinaryLogicCode-TRUE"
    ]
  },
  "seasonCalendarYear": {
    "type": "Property",
    "value": "2026"
  },
  "seasonName": {
    "type": "Property",
    "value": {
      "en": "Autumn/Winter"
    }
  },
  "source": {
    "type": "Property",
    "value": "Synthetic example. GTINs and GLNs use the GS1 prefix 950 reserved for GS1 demonstrations; organization and store are fictitious. Vocabulary: GS1 Web Vocabulary 1.18, Apache-2.0."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/gs1-web-vocabulary/models/WearableProduct/context.jsonld"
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
