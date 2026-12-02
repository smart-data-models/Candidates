<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Product
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://github.com/smart-data-models/Candidates/tree/master/standards/untp-v0.8.0)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **https://test.uncefact.org/vocabulary/Product . The ProductInformation class encapsulates detailed information regarding a specific product, including its identification details, manufacturer, and other pertinent details. Published standalone in the UNTP specification (artefacts/schema/v0.8.0/dpp/Product.json) independent of any specific credential wrapper; also used as the credentialSubject of a DigitalProductPassport (see the DigitalProductPassport model's `product` Relationship).**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Globally unique identifier of this product. Typically represented as a URI identifierScheme/Identifier URI or, if self-issued, as a did. Example: did:web:manufacturer.com:product:123456789.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Product'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `name[string]`: The product name as known to the market. Example: 600 Ah Lithium Battery.
- `description[string]`: Description of the product.
- `idScheme[object]`: The identifier scheme for this product. Eg a GS1 GTIN or an AU Livestock NLIS, or similar. If self issued then use the party ID of the issuer.
  - `id[uri]`: The URI of this identifier scheme
  - `name[string]`: The name of the identifier scheme. Example: Global Identifier Scheme Name.
- `modelNumber[string]`: Where available, the model number (for manufactured products) or material identification (for bulk materials)
- `batchNumber[string]`: Identifier of the specific production batch of the product. Unique within the product class. Example: 6789.
- `itemNumber[string]`: A number or code representing a specific serialised item of the product. Unique within product class. Example: 12345678.
- `idGranularity[string]`: The identification granularity for this product (item, batch, model). Example: model.
- `productImage[object]`: Reference information (location, type, name) of an image of the product.
  - `linkURL[uri]`: The URL of the target resource. Example: https://files.example-certifier.com/1234567.json.
  - `linkName[string]`: Display name for this link.
  - `digestMultibase[string]`: An optional multi-base encoded digest to ensure the content of the link has not changed. See https://www.w3.org/TR/vc-data-integrity/#resource-integrity for more information. Example: abc123-example-digest-invalid.
  - `mediaType[string]`: The media type of the target resource. Example: application/ld+json.
  - `linkType[string]`: The type of the target resource - drawn from a controlled vocabulary. Example: https://test.uncefact.org/vocabulary/linkTypes/dcc.
- `characteristics[object]`: A set of industry specific product information.
  - `@context[*]`: Optional JSON-LD scoped context used to declare vocabulary prefixes for extension properties. Most commonly a single-entry object that binds a prefix to an industry or vendor namespace (for example { battery: https://example-industry.org/battery/v1/ }), allowing extension keys in this characteristics object to be written as battery:batteryChemistry and expanded to IRIs in that namespace. When omitted, extension keys default to the UNTP characteristics namespace defined in the UNTP JSON-LD context.
- `productCategory[array]`: A code representing the product's class, typically using the UN CPC (United Nations Central Product Classification) https://unstats.un.org/unsd/classifications/Econ/cpc
- `relatedDocument[array]`: A list of links to documents providing additional product information. Documents that support a conformity claim (e.g. permits or certificates) SHOULD be referenced as claim evidence rather than here.
- `relatedParty[array]`: A list of parties with a defined relationship to this product
- `producedAtFacility[object]`: The Facility where the product batch was produced / manufactured.
  - `id[uri]`: Globally unique identifier of this facility. Typically represented as a URI identifierScheme/Identifier URI. Example: https://sample-location-register.com/987654321.
  - `name[string]`: Name of this facility as defined the location register. Example: Sample Factory A.
  - `registeredId[string]`: The registration number (alphanumeric) of the facility within the identifier scheme. Unique within the register. Example: 1234567.
- `productionDate[date]`: The ISO 8601 date on which the product batch or individual serialised item was manufactured. Example: 2024-04-25.
- `expiryDate[date]`: The date at which this product is no longer fit for use. Typically used for a food product use-by date but may also represent the usable life of any product. Example: 2027-04-25.
- `countryOfProduction[object]`: The country in which this item was produced / manufactured.using ISO-3166 code and name.
  - `countryCode[string]`: ISO 3166 country code This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL: https://vocabulary.uncefact.org/CountryId#
  - `countryName[string]`: Country Name as defined in ISO 3166
- `dimensions[object]`: The physical dimensions of the product. Not every dimension is relevant to every products. For example bulk materials may have weight and volume but not length, width, or height.weight:{value:10, unit:KGM}
  - `weight[object]`: the weight of the product. EG {value:10, unit:KGM}
  - `length[object]`: The length of the product or packaging eg {value:840, unit:MMT}
  - `width[object]`: The width of the product or packaging. eg {value:150, unit:MMT}
  - `height[object]`: The height of the product or packaging. eg {value:220, unit:MMT}
  - `volume[object]`: The displacement volume of the product. eg {value:7.5, unit:LTR}
- `materialProvenance[array]`: A list of materials provenance objects providing details on the origin and mass fraction of materials of the product or batch.
- `packaging[object]`: The packaging for this product.
  - `description[string]`: Description of the packaging.
  - `dimensions[object]`: dimensions of the packaging
  - `materialUsed[array]`: materials used for the packaging.
  - `packageLabel[array]`: An array of package labels that may appear on the packaging together with their meaning. Use for small images that represent certification marks or regulatory requirements. Large images should be linked as evidence to claims.
  - `performanceClaim[array]`: conformity claims made about the packaging.
- `productLabel[array]`: An array of labels that may appear on the product such as certification marks or regulatory labels.
- `performanceClaim[array]`: A list of performance claims (eg emissions intensity) for this product.
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `countryOfProduction`
- `id`
- `idGranularity`
- `idScheme`
- `name`
- `producedAtFacility`
- `productCategory`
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
Product:
  properties:
    id:
      type: string
      format: uri
      description: 'Globally unique identifier of this product. Typically represented as a URI identifierScheme/Identifier URI or, if self-issued, as a did. Example: did:web:manufacturer.com:product:123456789.'
    type:
      type: string
      enum:
      - Product
      description: NGSI-LD Entity type. It must be equal to 'Product'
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
      description: A sequence of characters giving the source of the entity data.
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    name:
      type: string
      description: 'The product name as known to the market. Example: 600 Ah Lithium Battery.'
      x-ngsi:
        type: Property
    description:
      type: string
      description: Description of the product.
      x-ngsi:
        type: Property
    idScheme:
      type: object
      required:
      - id
      - name
      description: 'The identifier scheme for this product.  Eg a GS1 GTIN or an AU Livestock NLIS, or similar. If self issued then use the party ID of the issuer.  '
      x-ngsi:
        type: Property
      properties:
        id:
          type: string
          format: uri
          description: The URI of this identifier scheme
        name:
          type: string
          description: 'The name of the identifier scheme. Example: Global Identifier Scheme Name.'
    modelNumber:
      type: string
      description: Where available, the model number (for manufactured products) or material identification (for bulk materials)
      x-ngsi:
        type: Property
    batchNumber:
      type: string
      description: 'Identifier of the specific production batch of the product.  Unique within the product class. Example: 6789.'
      x-ngsi:
        type: Property
    itemNumber:
      type: string
      description: 'A number or code representing a specific serialised item of the product. Unique within product class. Example: 12345678.'
      x-ngsi:
        type: Property
    idGranularity:
      type: string
      enum:
      - model
      - batch
      - item
      description: 'The identification granularity for this product (item, batch, model). Example: model.'
      x-ngsi:
        type: Property
    productImage:
      type: object
      description: Reference information (location, type, name) of an image of the product.
      x-ngsi:
        type: Property
      required:
      - linkURL
      - linkName
      properties:
        linkURL:
          type: string
          format: uri
          description: 'The URL of the target resource. Example: https://files.example-certifier.com/1234567.json.'
        linkName:
          type: string
          description: Display name for this link.
        digestMultibase:
          type: string
          description: 'An optional multi-base encoded digest to ensure the content of the link has not changed. See https://www.w3.org/TR/vc-data-integrity/#resource-integrity for more information. Example: abc123-example-digest-invalid.'
        mediaType:
          type: string
          description: 'The media type of the target resource. Example: application/ld+json.'
        linkType:
          type: string
          description: 'The type of the target resource - drawn from a controlled vocabulary. Example: https://test.uncefact.org/vocabulary/linkTypes/dcc.'
    characteristics:
      type: object
      description: 'A set of industry specific product information. '
      x-ngsi:
        type: Property
      properties:
        '@context':
          description: 'Optional JSON-LD scoped context used to declare vocabulary prefixes for extension properties. Most commonly a single-entry object that binds a prefix to an industry or vendor namespace (for example { battery: https://example-industry.org/battery/v1/ }), allowing extension keys in this characteristics object to be written as battery:batteryChemistry and expanded to IRIs in that namespace. When omitted, extension keys default to the UNTP characteristics namespace defined in the UNTP JSON-LD context.'
          oneOf:
          - type: object
          - type: array
            items:
              type:
              - string
              - object
    productCategory:
      type: array
      items:
        type: object
        description: A classification scheme and code / name representing a category value for a product, entity, or facility.
        required:
        - code
        - name
        - schemeId
        - schemeName
        properties:
          code:
            type: string
            description: 'classification code within the scheme. Example: 46410.'
          name:
            type: string
            description: 'Name of the classification represented by the code. Example: Primary cells and primary batteries.'
          definition:
            type: string
            description: A rich definition of this classification code.
          schemeId:
            type: string
            format: uri
            description: 'Classification scheme ID. Example: https://unstats.un.org/unsd/classifications/Econ/cpc/.'
          schemeName:
            type: string
            description: 'The name of the classification scheme. Example: UN Central Product Classification (CPC).'
      description: A code representing the product's class, typically using the UN CPC (United Nations Central Product Classification) https://unstats.un.org/unsd/classifications/Econ/cpc
      x-ngsi:
        type: Property
    relatedDocument:
      type: array
      items:
        type: object
        description: A structure to provide a URL link plus metadata associated with the link.
        required:
        - linkURL
        - linkName
        properties:
          linkURL:
            type: string
            format: uri
            description: 'The URL of the target resource. Example: https://files.example-certifier.com/1234567.json.'
          linkName:
            type: string
            description: Display name for this link.
          digestMultibase:
            type: string
            description: 'An optional multi-base encoded digest to ensure the content of the link has not changed. See https://www.w3.org/TR/vc-data-integrity/#resource-integrity for more information. Example: abc123-example-digest-invalid.'
          mediaType:
            type: string
            description: 'The media type of the target resource. Example: application/ld+json.'
          linkType:
            type: string
            description: 'The type of the target resource - drawn from a controlled vocabulary. Example: https://test.uncefact.org/vocabulary/linkTypes/dcc.'
      description: A list of links to documents providing additional product information. Documents that support a conformity claim (e.g. permits or certificates) SHOULD be referenced as claim evidence rather than here.
      x-ngsi:
        type: Property
    relatedParty:
      type: array
      items:
        type: object
        description: A party with a defined relationship to the referencing entity
        required:
        - role
        - party
        properties:
          role:
            type: string
            enum:
            - owner
            - producer
            - manufacturer
            - processor
            - remanufacturer
            - recycler
            - operator
            - serviceProvider
            - inspector
            - certifier
            - logisticsProvider
            - carrier
            - consignor
            - consignee
            - importer
            - exporter
            - distributor
            - retailer
            - brandOwner
            - regulator
            description: 'The role played by the party in this relationship. Example: owner.'
          party:
            type: object
            description: The party that has the specified role.
            required:
            - id
            - name
            properties:
              id:
                type: string
                format: uri
                description: 'Globally unique identifier of this party. Typically represented as a URI identifierScheme/Identifier URI. Example: https://sample-business-register.gov/123456789.'
              name:
                type: string
                description: 'Legal registered name of this party. Example: Sample Company Ltd.'
              description:
                type: string
                description: Description of the party including function and other names.
              registeredId:
                type: string
                description: 'The registration number (alphanumeric) of the Party within the register. Unique within the register. Example: 90664869327.'
              idScheme:
                type: object
                required:
                - id
                - name
                description: 'The identifier scheme of the party.  Typically a national business register or a global scheme such as GLEIF. '
                properties:
                  id:
                    type: string
                    format: uri
                    description: The URI of this identifier scheme
                  name:
                    type: string
                    description: 'The name of the identifier scheme. Example: Global Identifier Scheme Name.'
              registrationCountry:
                type: object
                description: the country in which this organisation is registered - using ISO-3166 code and name.
                required:
                - countryCode
                properties:
                  countryCode:
                    type: string
                    x-external-enumeration: https://vocabulary.uncefact.org/CountryId#
                    description: "ISO 3166 country code\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/CountryId#\n    "
                  countryName:
                    type: string
                    description: Country Name as defined in ISO 3166
              partyAddress:
                type: object
                description: The address of the party
                required:
                - streetAddress
                - postalCode
                - addressLocality
                - addressRegion
                - addressCountry
                properties:
                  streetAddress:
                    type: string
                    description: 'the street address as an unstructured string. Example: level 11, 15 London Circuit.'
                  postalCode:
                    type: string
                    description: 'The postal code or zip code for this address. Example: 2601.'
                  addressLocality:
                    type: string
                    description: 'The city, suburb or township name. Example: Acton.'
                  addressRegion:
                    type: string
                    description: 'The state or territory or province. Example: ACT.'
                  addressCountry:
                    type: object
                    description: The address country as an ISO-3166 two letter country code and name.
                    required:
                    - countryCode
                    properties:
                      countryCode: {}
                      countryName: {}
              organisationWebsite:
                type: string
                format: uri
                description: 'Website for this organisation. Example: https://example-company.com.'
              industryCategory:
                type: array
                items:
                  type: object
                  description: A classification scheme and code / name representing a category value for a product, entity, or facility.
                  required:
                  - code
                  - name
                  - schemeId
                  - schemeName
                  properties:
                    code:
                      type: string
                      description: 'classification code within the scheme. Example: 46410.'
                    name:
                      type: string
                      description: 'Name of the classification represented by the code. Example: Primary cells and primary batteries.'
                    definition:
                      type: string
                      description: A rich definition of this classification code.
                    schemeId:
                      type: string
                      format: uri
                      description: 'Classification scheme ID. Example: https://unstats.un.org/unsd/classifications/Econ/cpc/.'
                    schemeName:
                      type: string
                      description: 'The name of the classification scheme. Example: UN Central Product Classification (CPC).'
                description: The industry categories for this organisation.  Recommend use of UNCPC as the category scheme. for example - unstats.un.org/isic/1030
              partyAlsoKnownAs:
                type: array
                items:
                  type: object
                  required:
                  - id
                  - name
                  properties:
                    id:
                      type: string
                      format: uri
                      description: 'Globally unique identifier of this party. Typically represented as a URI identifierScheme/Identifier URI. Example: https://sample-business-register.gov/123456789.'
                    name:
                      type: string
                      description: 'Legal registered name of this party. Example: Sample Company Ltd.'
                    registeredId:
                      type: string
                      description: 'The registration number (alphanumeric) of the Party within the register. Unique within the register. Example: 90664869327.'
                description: An optional list of other registered identifiers for this organisation. For example DUNS, GLN, LEI, etc
      description: A list of parties with a defined relationship to this product
      x-ngsi:
        type: Property
    producedAtFacility:
      type: object
      required:
      - id
      - name
      description: The Facility where the product batch was produced / manufactured.
      x-ngsi:
        type: Property
      properties:
        id:
          type: string
          format: uri
          description: 'Globally unique identifier of this facility. Typically represented as a URI identifierScheme/Identifier URI. Example: https://sample-location-register.com/987654321.'
        name:
          type: string
          description: 'Name of this facility as defined the location register. Example: Sample Factory A.'
        registeredId:
          type: string
          description: 'The registration number (alphanumeric) of the facility within the identifier scheme. Unique within the register. Example: 1234567.'
    productionDate:
      type: string
      format: date
      description: 'The ISO 8601 date on which the product batch or individual serialised item was manufactured. Example: 2024-04-25.'
      x-ngsi:
        type: Property
    expiryDate:
      type: string
      format: date
      description: 'The date at which this product is no longer fit for use. Typically used for a food product use-by date but may also represent the usable life of any product. Example: 2027-04-25.'
      x-ngsi:
        type: Property
    countryOfProduction:
      type: object
      description: The country in which this item was produced / manufactured.using ISO-3166 code and name.
      x-ngsi:
        type: Property
      required:
      - countryCode
      properties:
        countryCode:
          type: string
          x-external-enumeration: https://vocabulary.uncefact.org/CountryId#
          description: "ISO 3166 country code\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/CountryId#\n    "
        countryName:
          type: string
          description: Country Name as defined in ISO 3166
    dimensions:
      type: object
      description: The physical dimensions of the product. Not every dimension is relevant to every products.  For example bulk materials may have weight and volume but not length, width, or height.weight:{value:10, unit:KGM}
      x-ngsi:
        type: Property
      properties:
        weight:
          type: object
          description: the weight of the product. EG {value:10, unit:KGM}
          required:
          - value
          - unit
          properties:
            value:
              type: number
              description: 'The numeric value of the measure. Example: 10.'
            upperTolerance:
              type: number
              description: The upper tolerance associated with this measure expressed in the same units as the measure.  For example value=10, upperTolerance=0.1, unit=KGM would mean that this measure is 10kg + 0.1kg
            lowerTolerance:
              type: number
              description: The lower tolerance associated with this measure expressed in the same units as the measure.  For example value=10, lowerTolerance=0.1, unit=KGM would mean that this measure is 10kg - 0.1kg
            unit:
              type: string
              x-external-enumeration: https://vocabulary.uncefact.org/UnitMeasureCode#
              description: "Unit of measure drawn from the UNECE Rec20 measure code list.\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/UnitMeasureCode#\n    "
        length:
          type: object
          description: The length of the product or packaging eg {value:840, unit:MMT}
          required:
          - value
          - unit
          properties:
            value:
              type: number
              description: 'The numeric value of the measure. Example: 10.'
            upperTolerance:
              type: number
              description: The upper tolerance associated with this measure expressed in the same units as the measure.  For example value=10, upperTolerance=0.1, unit=KGM would mean that this measure is 10kg + 0.1kg
            lowerTolerance:
              type: number
              description: The lower tolerance associated with this measure expressed in the same units as the measure.  For example value=10, lowerTolerance=0.1, unit=KGM would mean that this measure is 10kg - 0.1kg
            unit:
              type: string
              x-external-enumeration: https://vocabulary.uncefact.org/UnitMeasureCode#
              description: "Unit of measure drawn from the UNECE Rec20 measure code list.\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/UnitMeasureCode#\n    "
        width:
          type: object
          description: The width of the product or packaging. eg {value:150, unit:MMT}
          required:
          - value
          - unit
          properties:
            value:
              type: number
              description: 'The numeric value of the measure. Example: 10.'
            upperTolerance:
              type: number
              description: The upper tolerance associated with this measure expressed in the same units as the measure.  For example value=10, upperTolerance=0.1, unit=KGM would mean that this measure is 10kg + 0.1kg
            lowerTolerance:
              type: number
              description: The lower tolerance associated with this measure expressed in the same units as the measure.  For example value=10, lowerTolerance=0.1, unit=KGM would mean that this measure is 10kg - 0.1kg
            unit:
              type: string
              x-external-enumeration: https://vocabulary.uncefact.org/UnitMeasureCode#
              description: "Unit of measure drawn from the UNECE Rec20 measure code list.\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/UnitMeasureCode#\n    "
        height:
          type: object
          description: The height of the product or packaging. eg {value:220, unit:MMT}
          required:
          - value
          - unit
          properties:
            value:
              type: number
              description: 'The numeric value of the measure. Example: 10.'
            upperTolerance:
              type: number
              description: The upper tolerance associated with this measure expressed in the same units as the measure.  For example value=10, upperTolerance=0.1, unit=KGM would mean that this measure is 10kg + 0.1kg
            lowerTolerance:
              type: number
              description: The lower tolerance associated with this measure expressed in the same units as the measure.  For example value=10, lowerTolerance=0.1, unit=KGM would mean that this measure is 10kg - 0.1kg
            unit:
              type: string
              x-external-enumeration: https://vocabulary.uncefact.org/UnitMeasureCode#
              description: "Unit of measure drawn from the UNECE Rec20 measure code list.\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/UnitMeasureCode#\n    "
        volume:
          type: object
          description: The displacement volume of the product. eg {value:7.5, unit:LTR}
          required:
          - value
          - unit
          properties:
            value:
              type: number
              description: 'The numeric value of the measure. Example: 10.'
            upperTolerance:
              type: number
              description: The upper tolerance associated with this measure expressed in the same units as the measure.  For example value=10, upperTolerance=0.1, unit=KGM would mean that this measure is 10kg + 0.1kg
            lowerTolerance:
              type: number
              description: The lower tolerance associated with this measure expressed in the same units as the measure.  For example value=10, lowerTolerance=0.1, unit=KGM would mean that this measure is 10kg - 0.1kg
            unit:
              type: string
              x-external-enumeration: https://vocabulary.uncefact.org/UnitMeasureCode#
              description: "Unit of measure drawn from the UNECE Rec20 measure code list.\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/UnitMeasureCode#\n    "
    materialProvenance:
      type: array
      items:
        type: object
        description: The material class encapsulates details about the origin or source of raw materials in a product, including the country of origin and the mass fraction.
        required:
        - name
        - originCountry
        - materialType
        - massFraction
        properties:
          name:
            type: string
            description: 'Name of this material (eg Egyptian Cotton). Example: Lithium Spodumene.'
          originCountry:
            type: object
            description: A ISO 3166-1 code representing the country of origin of the component or ingredient.
            required:
            - countryCode
            properties:
              countryCode:
                type: string
                x-external-enumeration: https://vocabulary.uncefact.org/CountryId#
                description: "ISO 3166 country code\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/CountryId#\n    "
              countryName:
                type: string
                description: Country Name as defined in ISO 3166
          materialType:
            type: object
            description: The type of this material - as a value drawn from a controlled vocabulary eg from UN Framework Classification for Resources (UNFC).
            required:
            - code
            - name
            - schemeId
            - schemeName
            properties:
              code:
                type: string
                description: 'classification code within the scheme. Example: 46410.'
              name:
                type: string
                description: 'Name of the classification represented by the code. Example: Primary cells and primary batteries.'
              definition:
                type: string
                description: A rich definition of this classification code.
              schemeId:
                type: string
                format: uri
                description: 'Classification scheme ID. Example: https://unstats.un.org/unsd/classifications/Econ/cpc/.'
              schemeName:
                type: string
                description: 'The name of the classification scheme. Example: UN Central Product Classification (CPC).'
          massFraction:
            maximum: 1
            minimum: 0
            type: number
            description: 'The mass fraction as a decimal of the product (or facility reporting period)  represented by this material. Example: 0.2.'
          mass:
            type: object
            description: The mass of the material component.
            required:
            - value
            - unit
            properties:
              value:
                type: number
                description: 'The numeric value of the measure. Example: 10.'
              upperTolerance:
                type: number
                description: The upper tolerance associated with this measure expressed in the same units as the measure.  For example value=10, upperTolerance=0.1, unit=KGM would mean that this measure is 10kg + 0.1kg
              lowerTolerance:
                type: number
                description: The lower tolerance associated with this measure expressed in the same units as the measure.  For example value=10, lowerTolerance=0.1, unit=KGM would mean that this measure is 10kg - 0.1kg
              unit:
                type: string
                x-external-enumeration: https://vocabulary.uncefact.org/UnitMeasureCode#
                description: "Unit of measure drawn from the UNECE Rec20 measure code list.\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/UnitMeasureCode#\n    "
          recycledMassFraction:
            maximum: 1
            minimum: 0
            type: number
            description: 'Mass fraction of this material that is recycled (eg 50% recycled Lithium). Example: 0.5.'
          hazardous:
            type: boolean
            description: Indicates whether this material is hazardous. If true then the materialSafetyInformation property must be present
          symbol:
            type: object
            description: 'Based 64 encoded binary used to represent a visual symbol for a given material. '
            required:
            - name
            - imageData
            - mediaType
            properties:
              name:
                type: string
                description: 'the display name for this image. Example: certification trust mark.'
              description:
                type: string
                description: The detailed description / supporting information for this image.
              imageData:
                type: string
                format: byte
                description: The image data encoded as a base64 string.
              mediaType:
                type: string
                x-external-enumeration: https://mimetype.io/
                description: "The media type of this image (eg image/png)\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://mimetype.io/\n    "
          materialSafetyInformation:
            type: object
            description: Reference to further information about safe handling of this hazardous material (for example a link to a material safety data sheet)
            required:
            - linkURL
            - linkName
            properties:
              linkURL:
                type: string
                format: uri
                description: 'The URL of the target resource. Example: https://files.example-certifier.com/1234567.json.'
              linkName:
                type: string
                description: Display name for this link.
              digestMultibase:
                type: string
                description: 'An optional multi-base encoded digest to ensure the content of the link has not changed. See https://www.w3.org/TR/vc-data-integrity/#resource-integrity for more information. Example: abc123-example-digest-invalid.'
              mediaType:
                type: string
                description: 'The media type of the target resource. Example: application/ld+json.'
              linkType:
                type: string
                description: 'The type of the target resource - drawn from a controlled vocabulary. Example: https://test.uncefact.org/vocabulary/linkTypes/dcc.'
      description: A list of materials provenance objects providing details on the origin and mass fraction of materials of the product or batch.
      x-ngsi:
        type: Property
    packaging:
      type: object
      description: The packaging for this product.
      x-ngsi:
        type: Property
      required:
      - description
      - dimensions
      - materialUsed
      properties:
        description:
          type: string
          description: Description of the packaging.
        dimensions:
          type: object
          description: dimensions of the packaging
          properties:
            weight:
              type: object
              description: the weight of the product. EG {value:10, unit:KGM}
              required:
              - value
              - unit
              properties:
                value:
                  type: number
                  description: 'The numeric value of the measure. Example: 10.'
                upperTolerance:
                  type: number
                  description: The upper tolerance associated with this measure expressed in the same units as the measure.  For example value=10, upperTolerance=0.1, unit=KGM would mean that this measure is 10kg + 0.1kg
                lowerTolerance:
                  type: number
                  description: The lower tolerance associated with this measure expressed in the same units as the measure.  For example value=10, lowerTolerance=0.1, unit=KGM would mean that this measure is 10kg - 0.1kg
                unit:
                  type: string
                  x-external-enumeration: https://vocabulary.uncefact.org/UnitMeasureCode#
                  description: "Unit of measure drawn from the UNECE Rec20 measure code list.\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/UnitMeasureCode#\n    "
            length:
              type: object
              description: The length of the product or packaging eg {value:840, unit:MMT}
              required:
              - value
              - unit
              properties:
                value:
                  type: number
                  description: 'The numeric value of the measure. Example: 10.'
                upperTolerance:
                  type: number
                  description: The upper tolerance associated with this measure expressed in the same units as the measure.  For example value=10, upperTolerance=0.1, unit=KGM would mean that this measure is 10kg + 0.1kg
                lowerTolerance:
                  type: number
                  description: The lower tolerance associated with this measure expressed in the same units as the measure.  For example value=10, lowerTolerance=0.1, unit=KGM would mean that this measure is 10kg - 0.1kg
                unit:
                  type: string
                  x-external-enumeration: https://vocabulary.uncefact.org/UnitMeasureCode#
                  description: "Unit of measure drawn from the UNECE Rec20 measure code list.\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/UnitMeasureCode#\n    "
            width:
              type: object
              description: The width of the product or packaging. eg {value:150, unit:MMT}
              required:
              - value
              - unit
              properties:
                value:
                  type: number
                  description: 'The numeric value of the measure. Example: 10.'
                upperTolerance:
                  type: number
                  description: The upper tolerance associated with this measure expressed in the same units as the measure.  For example value=10, upperTolerance=0.1, unit=KGM would mean that this measure is 10kg + 0.1kg
                lowerTolerance:
                  type: number
                  description: The lower tolerance associated with this measure expressed in the same units as the measure.  For example value=10, lowerTolerance=0.1, unit=KGM would mean that this measure is 10kg - 0.1kg
                unit:
                  type: string
                  x-external-enumeration: https://vocabulary.uncefact.org/UnitMeasureCode#
                  description: "Unit of measure drawn from the UNECE Rec20 measure code list.\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/UnitMeasureCode#\n    "
            height:
              type: object
              description: The height of the product or packaging. eg {value:220, unit:MMT}
              required:
              - value
              - unit
              properties:
                value:
                  type: number
                  description: 'The numeric value of the measure. Example: 10.'
                upperTolerance:
                  type: number
                  description: The upper tolerance associated with this measure expressed in the same units as the measure.  For example value=10, upperTolerance=0.1, unit=KGM would mean that this measure is 10kg + 0.1kg
                lowerTolerance:
                  type: number
                  description: The lower tolerance associated with this measure expressed in the same units as the measure.  For example value=10, lowerTolerance=0.1, unit=KGM would mean that this measure is 10kg - 0.1kg
                unit:
                  type: string
                  x-external-enumeration: https://vocabulary.uncefact.org/UnitMeasureCode#
                  description: "Unit of measure drawn from the UNECE Rec20 measure code list.\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/UnitMeasureCode#\n    "
            volume:
              type: object
              description: The displacement volume of the product. eg {value:7.5, unit:LTR}
              required:
              - value
              - unit
              properties:
                value:
                  type: number
                  description: 'The numeric value of the measure. Example: 10.'
                upperTolerance:
                  type: number
                  description: The upper tolerance associated with this measure expressed in the same units as the measure.  For example value=10, upperTolerance=0.1, unit=KGM would mean that this measure is 10kg + 0.1kg
                lowerTolerance:
                  type: number
                  description: The lower tolerance associated with this measure expressed in the same units as the measure.  For example value=10, lowerTolerance=0.1, unit=KGM would mean that this measure is 10kg - 0.1kg
                unit:
                  type: string
                  x-external-enumeration: https://vocabulary.uncefact.org/UnitMeasureCode#
                  description: "Unit of measure drawn from the UNECE Rec20 measure code list.\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/UnitMeasureCode#\n    "
        materialUsed:
          type: array
          items:
            type: object
            description: The material class encapsulates details about the origin or source of raw materials in a product, including the country of origin and the mass fraction.
            required:
            - name
            - originCountry
            - materialType
            - massFraction
            properties:
              name:
                type: string
                description: 'Name of this material (eg Egyptian Cotton). Example: Lithium Spodumene.'
              originCountry:
                type: object
                description: A ISO 3166-1 code representing the country of origin of the component or ingredient.
                required:
                - countryCode
                properties:
                  countryCode:
                    type: string
                    x-external-enumeration: https://vocabulary.uncefact.org/CountryId#
                    description: "ISO 3166 country code\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/CountryId#\n    "
                  countryName:
                    type: string
                    description: Country Name as defined in ISO 3166
              materialType:
                type: object
                description: The type of this material - as a value drawn from a controlled vocabulary eg from UN Framework Classification for Resources (UNFC).
                required:
                - code
                - name
                - schemeId
                - schemeName
                properties:
                  code:
                    type: string
                    description: 'classification code within the scheme. Example: 46410.'
                  name:
                    type: string
                    description: 'Name of the classification represented by the code. Example: Primary cells and primary batteries.'
                  definition:
                    type: string
                    description: A rich definition of this classification code.
                  schemeId:
                    type: string
                    format: uri
                    description: 'Classification scheme ID. Example: https://unstats.un.org/unsd/classifications/Econ/cpc/.'
                  schemeName:
                    type: string
                    description: 'The name of the classification scheme. Example: UN Central Product Classification (CPC).'
              massFraction:
                maximum: 1
                minimum: 0
                type: number
                description: 'The mass fraction as a decimal of the product (or facility reporting period)  represented by this material. Example: 0.2.'
              mass:
                type: object
                description: The mass of the material component.
                required:
                - value
                - unit
                properties:
                  value:
                    type: number
                    description: 'The numeric value of the measure. Example: 10.'
                  upperTolerance:
                    type: number
                    description: The upper tolerance associated with this measure expressed in the same units as the measure.  For example value=10, upperTolerance=0.1, unit=KGM would mean that this measure is 10kg + 0.1kg
                  lowerTolerance:
                    type: number
                    description: The lower tolerance associated with this measure expressed in the same units as the measure.  For example value=10, lowerTolerance=0.1, unit=KGM would mean that this measure is 10kg - 0.1kg
                  unit:
                    type: string
                    x-external-enumeration: https://vocabulary.uncefact.org/UnitMeasureCode#
                    description: "Unit of measure drawn from the UNECE Rec20 measure code list.\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/UnitMeasureCode#\n    "
              recycledMassFraction:
                maximum: 1
                minimum: 0
                type: number
                description: 'Mass fraction of this material that is recycled (eg 50% recycled Lithium). Example: 0.5.'
              hazardous:
                type: boolean
                description: Indicates whether this material is hazardous. If true then the materialSafetyInformation property must be present
              symbol:
                type: object
                description: 'Based 64 encoded binary used to represent a visual symbol for a given material. '
                required:
                - name
                - imageData
                - mediaType
                properties:
                  name:
                    type: string
                    description: 'the display name for this image. Example: certification trust mark.'
                  description:
                    type: string
                    description: The detailed description / supporting information for this image.
                  imageData:
                    type: string
                    format: byte
                    description: The image data encoded as a base64 string.
                  mediaType:
                    type: string
                    x-external-enumeration: https://mimetype.io/
                    description: "The media type of this image (eg image/png)\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://mimetype.io/\n    "
              materialSafetyInformation:
                type: object
                description: Reference to further information about safe handling of this hazardous material (for example a link to a material safety data sheet)
                required:
                - linkURL
                - linkName
                properties:
                  linkURL:
                    type: string
                    format: uri
                    description: 'The URL of the target resource. Example: https://files.example-certifier.com/1234567.json.'
                  linkName:
                    type: string
                    description: Display name for this link.
                  digestMultibase:
                    type: string
                    description: 'An optional multi-base encoded digest to ensure the content of the link has not changed. See https://www.w3.org/TR/vc-data-integrity/#resource-integrity for more information. Example: abc123-example-digest-invalid.'
                  mediaType:
                    type: string
                    description: 'The media type of the target resource. Example: application/ld+json.'
                  linkType:
                    type: string
                    description: 'The type of the target resource - drawn from a controlled vocabulary. Example: https://test.uncefact.org/vocabulary/linkTypes/dcc.'
          description: materials used for the packaging.
        packageLabel:
          type: array
          items:
            type: object
            description: A binary image encoded as base64 text and embedded into the data.  Use this for small images like certification trust marks or regulated labels.  Large images should be external links.
            required:
            - name
            - imageData
            - mediaType
            properties:
              name:
                type: string
                description: 'the display name for this image. Example: certification trust mark.'
              description:
                type: string
                description: The detailed description / supporting information for this image.
              imageData:
                type: string
                format: byte
                description: The image data encoded as a base64 string.
              mediaType:
                type: string
                x-external-enumeration: https://mimetype.io/
                description: "The media type of this image (eg image/png)\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://mimetype.io/\n    "
          description: An array of package labels that may appear on the packaging together with their meaning. Use for small images that represent certification marks or regulatory requirements. Large images should be linked as evidence to claims.
        performanceClaim:
          type: array
          items:
            type: object
            description: A performance claim about a product, facility, or organisation that is made against a well defined criterion.
            required:
            - id
            - name
            - referenceCriteria
            - claimDate
            - claimedPerformance
            - conformityTopic
            properties:
              id:
                type: string
                format: uri
                description: 'Globally unique identifier of this claim. Typically represented as a URI companyURL/claimID URI or a UUID. Example: https://sample-company.com/claim/e78dab5d-b6f6-4bc4-a458-7feb039f6cb3.'
              name:
                type: string
                description: 'Name of this claim - typically similar or the same as the referenced criterion name. Example: Sample company Forced Labour claim.'
              description:
                type: string
                description: Description of this conformity claim
              referenceCriteria:
                type: array
                items:
                  type: object
                  required:
                  - id
                  - name
                  properties:
                    id:
                      type: string
                      format: uri
                      description: 'Globally unique identifier of this conformity criterion. Typically represented as a URI SchemeOwner/CriterionID URI. Example: https://vocabulary.sample-scheme.org/criterion/lb/v1.0.'
                    name:
                      type: string
                      description: 'Name of this criterion as defined by the scheme owner. Example: Forced labour assessment criterion.'
                description: The criterion against which the claim is made.
              referenceRegulation:
                type: array
                items:
                  type: object
                  required:
                  - id
                  - name
                  properties:
                    id:
                      type: string
                      format: uri
                      description: 'Globally unique identifier of this standard. Typically represented as a URI government/regulation URI. Example: https://regulations.country.gov/ABC-12345.'
                    name:
                      type: string
                      description: 'Name of this regulation as defined by the regulator. Example: Due Diligence Directove.'
                description: List of references to regulation to which conformity is claimed claimed for this product
              referenceStandard:
                type: array
                items:
                  type: object
                  required:
                  - id
                  - name
                  properties:
                    id:
                      type: string
                      format: uri
                      description: 'Globally unique identifier of this standard. Typically represented as a URI issuer/standard URI. Example: https://sample-standards.org/A1234.'
                    name:
                      type: string
                      description: 'Name for this standard. Example: Labour rights standard.'
                description: List of references to standards to which conformity is claimed claimed for this product
              claimDate:
                type: string
                format: date
                description: That date on which the claimed performance is applicable.
              applicablePeriod:
                type: object
                description: The applicable reporting period for this facility record.
                required:
                - startDate
                - endDate
                properties:
                  startDate:
                    type: string
                    format: date
                    description: The period start date
                  endDate:
                    type: string
                    format: date
                    description: The period end date
                  periodInformation:
                    type: string
                    description: Additional information relevant to this reporting period
              claimedPerformance:
                type: array
                items:
                  type: object
                  description: A claimed, assessed, or required performance level defined either by a scoring system or a numeric measure. When a numeric measure is provided, the metric classifying the measurement is required. When only a score is provided, the scoring framework is discoverable via the conformity scheme or criterion.
                  dependentRequired:
                    measure:
                    - metric
                  properties:
                    metric:
                      type: object
                      required:
                      - id
                      - name
                      description: The metric (eg material emissions intensity CO2e/Kg or percentage of young workers) that is measured.
                      properties:
                        id:
                          type: string
                          format: uri
                          description: 'Globally unique identifier of this reporting metric. Example: https://authority.gov/schemeABC/123456789.'
                        name:
                          type: string
                          description: 'A human readable name for this metric (for example water usage per Kg of material). Example: emissions intensity.'
                    measure:
                      type: object
                      description: The measured performance value
                      required:
                      - value
                      - unit
                      properties:
                        value:
                          type: number
                          description: 'The numeric value of the measure. Example: 10.'
                        upperTolerance:
                          type: number
                          description: The upper tolerance associated with this measure expressed in the same units as the measure.  For example value=10, upperTolerance=0.1, unit=KGM would mean that this measure is 10kg + 0.1kg
                        lowerTolerance:
                          type: number
                          description: The lower tolerance associated with this measure expressed in the same units as the measure.  For example value=10, lowerTolerance=0.1, unit=KGM would mean that this measure is 10kg - 0.1kg
                        unit:
                          type: string
                          x-external-enumeration: https://vocabulary.uncefact.org/UnitMeasureCode#
                          description: "Unit of measure drawn from the UNECE Rec20 measure code list.\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/UnitMeasureCode#\n    "
                    score:
                      type: object
                      description: A performance score (eg AA) drawn from a scoring framework defined by the scheme or criterion.
                      required:
                      - code
                      properties:
                        code:
                          type: string
                          description: The coded value for this score (eg AAA)
                        rank:
                          type: integer
                          description: The ranking of this score within the scoring framework - using an integer where 1 is the highest rank.
                        definition:
                          type: string
                          description: A description of the meaning of this score.
                description: 'The claimed performance level '
              evidence:
                type: array
                items:
                  type: object
                  description: A structure to provide a URL link plus metadata associated with the link.
                  required:
                  - linkURL
                  - linkName
                  properties:
                    linkURL:
                      type: string
                      format: uri
                      description: 'The URL of the target resource. Example: https://files.example-certifier.com/1234567.json.'
                    linkName:
                      type: string
                      description: Display name for this link.
                    digestMultibase:
                      type: string
                      description: 'An optional multi-base encoded digest to ensure the content of the link has not changed. See https://www.w3.org/TR/vc-data-integrity/#resource-integrity for more information. Example: abc123-example-digest-invalid.'
                    mediaType:
                      type: string
                      description: 'The media type of the target resource. Example: application/ld+json.'
                    linkType:
                      type: string
                      description: 'The type of the target resource - drawn from a controlled vocabulary. Example: https://test.uncefact.org/vocabulary/linkTypes/dcc.'
                description: A URI pointing to the evidence supporting the claim. SHOULD be a URL to a UNTP Digital Conformity Credential (DCC)
              conformityTopic:
                type: array
                items:
                  type: object
                  description: The UNTP standard classification scheme for conformity topic.  see http://vocabulary.uncefact.org/ConformityTopic
                  required:
                  - id
                  - name
                  properties:
                    id:
                      type: string
                      format: uri
                      description: The unique identifier for this conformity topic
                    name:
                      type: string
                      description: 'The human readable name for this conformity topic. Example: forced-labour.'
                    definition:
                      type: string
                      description: The rich definition of this conformity topic.
                description: The conformity topic category for this assessment
          description: conformity claims made about the packaging.
    productLabel:
      type: array
      items:
        type: object
        description: A binary image encoded as base64 text and embedded into the data.  Use this for small images like certification trust marks or regulated labels.  Large images should be external links.
        required:
        - name
        - imageData
        - mediaType
        properties:
          name:
            type: string
            description: 'the display name for this image. Example: certification trust mark.'
          description:
            type: string
            description: The detailed description / supporting information for this image.
          imageData:
            type: string
            format: byte
            description: The image data encoded as a base64 string.
          mediaType:
            type: string
            x-external-enumeration: https://mimetype.io/
            description: "The media type of this image (eg image/png)\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://mimetype.io/\n    "
      description: An array of labels that may appear on the product such as certification marks or regulatory labels.
      x-ngsi:
        type: Property
    performanceClaim:
      type: array
      items:
        type: object
        description: A performance claim about a product, facility, or organisation that is made against a well defined criterion.
        required:
        - id
        - name
        - referenceCriteria
        - claimDate
        - claimedPerformance
        - conformityTopic
        properties:
          id:
            type: string
            format: uri
            description: 'Globally unique identifier of this claim. Typically represented as a URI companyURL/claimID URI or a UUID. Example: https://sample-company.com/claim/e78dab5d-b6f6-4bc4-a458-7feb039f6cb3.'
          name:
            type: string
            description: 'Name of this claim - typically similar or the same as the referenced criterion name. Example: Sample company Forced Labour claim.'
          description:
            type: string
            description: Description of this conformity claim
          referenceCriteria:
            type: array
            items:
              type: object
              required:
              - id
              - name
              properties:
                id:
                  type: string
                  format: uri
                  description: 'Globally unique identifier of this conformity criterion. Typically represented as a URI SchemeOwner/CriterionID URI. Example: https://vocabulary.sample-scheme.org/criterion/lb/v1.0.'
                name:
                  type: string
                  description: 'Name of this criterion as defined by the scheme owner. Example: Forced labour assessment criterion.'
            description: The criterion against which the claim is made.
          referenceRegulation:
            type: array
            items:
              type: object
              required:
              - id
              - name
              properties:
                id:
                  type: string
                  format: uri
                  description: 'Globally unique identifier of this standard. Typically represented as a URI government/regulation URI. Example: https://regulations.country.gov/ABC-12345.'
                name:
                  type: string
                  description: 'Name of this regulation as defined by the regulator. Example: Due Diligence Directove.'
            description: List of references to regulation to which conformity is claimed claimed for this product
          referenceStandard:
            type: array
            items:
              type: object
              required:
              - id
              - name
              properties:
                id:
                  type: string
                  format: uri
                  description: 'Globally unique identifier of this standard. Typically represented as a URI issuer/standard URI. Example: https://sample-standards.org/A1234.'
                name:
                  type: string
                  description: 'Name for this standard. Example: Labour rights standard.'
            description: List of references to standards to which conformity is claimed claimed for this product
          claimDate:
            type: string
            format: date
            description: That date on which the claimed performance is applicable.
          applicablePeriod:
            type: object
            description: The applicable reporting period for this facility record.
            required:
            - startDate
            - endDate
            properties:
              startDate:
                type: string
                format: date
                description: The period start date
              endDate:
                type: string
                format: date
                description: The period end date
              periodInformation:
                type: string
                description: Additional information relevant to this reporting period
          claimedPerformance:
            type: array
            items:
              type: object
              description: A claimed, assessed, or required performance level defined either by a scoring system or a numeric measure. When a numeric measure is provided, the metric classifying the measurement is required. When only a score is provided, the scoring framework is discoverable via the conformity scheme or criterion.
              dependentRequired:
                measure:
                - metric
              properties:
                metric:
                  type: object
                  required:
                  - id
                  - name
                  description: The metric (eg material emissions intensity CO2e/Kg or percentage of young workers) that is measured.
                  properties:
                    id:
                      type: string
                      format: uri
                      description: 'Globally unique identifier of this reporting metric. Example: https://authority.gov/schemeABC/123456789.'
                    name:
                      type: string
                      description: 'A human readable name for this metric (for example water usage per Kg of material). Example: emissions intensity.'
                measure:
                  type: object
                  description: The measured performance value
                  required:
                  - value
                  - unit
                  properties:
                    value:
                      type: number
                      description: 'The numeric value of the measure. Example: 10.'
                    upperTolerance:
                      type: number
                      description: The upper tolerance associated with this measure expressed in the same units as the measure.  For example value=10, upperTolerance=0.1, unit=KGM would mean that this measure is 10kg + 0.1kg
                    lowerTolerance:
                      type: number
                      description: The lower tolerance associated with this measure expressed in the same units as the measure.  For example value=10, lowerTolerance=0.1, unit=KGM would mean that this measure is 10kg - 0.1kg
                    unit:
                      type: string
                      x-external-enumeration: https://vocabulary.uncefact.org/UnitMeasureCode#
                      description: "Unit of measure drawn from the UNECE Rec20 measure code list.\n\n    This is an enumerated value, but the list of valid values are too big, or change too often to include here. You can access the list of allowable values at this URL:  https://vocabulary.uncefact.org/UnitMeasureCode#\n    "
                score:
                  type: object
                  description: A performance score (eg AA) drawn from a scoring framework defined by the scheme or criterion.
                  required:
                  - code
                  properties:
                    code:
                      type: string
                      description: The coded value for this score (eg AAA)
                    rank:
                      type: integer
                      description: The ranking of this score within the scoring framework - using an integer where 1 is the highest rank.
                    definition:
                      type: string
                      description: A description of the meaning of this score.
            description: 'The claimed performance level '
          evidence:
            type: array
            items:
              type: object
              description: A structure to provide a URL link plus metadata associated with the link.
              required:
              - linkURL
              - linkName
              properties:
                linkURL:
                  type: string
                  format: uri
                  description: 'The URL of the target resource. Example: https://files.example-certifier.com/1234567.json.'
                linkName:
                  type: string
                  description: Display name for this link.
                digestMultibase:
                  type: string
                  description: 'An optional multi-base encoded digest to ensure the content of the link has not changed. See https://www.w3.org/TR/vc-data-integrity/#resource-integrity for more information. Example: abc123-example-digest-invalid.'
                mediaType:
                  type: string
                  description: 'The media type of the target resource. Example: application/ld+json.'
                linkType:
                  type: string
                  description: 'The type of the target resource - drawn from a controlled vocabulary. Example: https://test.uncefact.org/vocabulary/linkTypes/dcc.'
            description: A URI pointing to the evidence supporting the claim. SHOULD be a URL to a UNTP Digital Conformity Credential (DCC)
          conformityTopic:
            type: array
            items:
              type: object
              description: The UNTP standard classification scheme for conformity topic.  see http://vocabulary.uncefact.org/ConformityTopic
              required:
              - id
              - name
              properties:
                id:
                  type: string
                  format: uri
                  description: The unique identifier for this conformity topic
                name:
                  type: string
                  description: 'The human readable name for this conformity topic. Example: forced-labour.'
                definition:
                  type: string
                  description: The rich definition of this conformity topic.
            description: The conformity topic category for this assessment
      description: A list of performance claims (eg emissions intensity) for this product.
      x-ngsi:
        type: Property
  type: object
  description: https://test.uncefact.org/vocabulary/Product . The ProductInformation class encapsulates detailed information regarding a specific product, including its identification details, manufacturer, and other pertinent details. Published standalone in the UNTP specification (artefacts/schema/v0.8.0/dpp/Product.json) independent of any specific credential wrapper; also used as the credentialSubject of a DigitalProductPassport (see the DigitalProductPassport model's `product` Relationship).
  required:
  - id
  - type
  - name
  - idScheme
  - idGranularity
  - productCategory
  - producedAtFacility
  - countryOfProduction
  x-version: 0.0.1
  x-model-tags: UNTP,DigitalProductPassport,Product
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/untp-v0.8.0/models/Product/schema.json
  x-license-url: https://github.com/smart-data-models/Candidates/tree/master/standards/untp-v0.8.0
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Product NGSI-v2 key-values Example

Here is an example of a Product in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "https://id.sample-battery.example.com/product/bat-75kwh-2025",
  "type": "Product",
  "dateCreated": "2025-03-01T00:00:00Z",
  "dateModified": "2025-03-01T00:00:00Z",
  "source": "https://opensource.unicc.org/un/unece/uncefact/spec-untp (artefacts/samples/v0.8.0/dpp/DigitalProductPassport_battery_instance.json)",
  "dataProvider": "UNTP sample data (illustrative)",
  "name": "75 kWh Li-ion Battery Pack",
  "description": "75 kWh NMC 811 lithium-ion battery pack for electric vehicle applications. Assembled at the Sample Battery Factory in Salzgitter, Germany. Energy density 166 Wh/kg, designed for 1500+ charge cycles.",
  "idScheme": {
    "id": "https://id.sample-battery.example.com",
    "name": "Sample Product Identifier Scheme"
  },
  "modelNumber": "BAT-NMC811-75",
  "batchNumber": "2025-SZG-0342",
  "itemNumber": "BAT-75-2025-00471",
  "idGranularity": "item",
  "productCategory": [
    {
      "code": "46410",
      "name": "Primary cells and primary batteries",
      "definition": "Primary cells and primary batteries and parts thereof.",
      "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
      "schemeName": "UN Central Product Classification (CPC)"
    }
  ],
  "characteristics": {
    "batteryChemistry": "NMC 811 (LiNi0.8Mn0.1Co0.1O2)",
    "batteryCategory": "EV",
    "ratedCapacity": {
      "value": 150,
      "unit": "Ah"
    },
    "certifiedUsableEnergy": {
      "value": 75,
      "unit": "kWh"
    },
    "nominalVoltage": {
      "value": 400,
      "unit": "V"
    },
    "minimumVoltage": {
      "value": 280,
      "unit": "V"
    },
    "maximumVoltage": {
      "value": 450,
      "unit": "V"
    },
    "originalPowerCapability": {
      "value": 250000,
      "unit": "W"
    },
    "maximumPermittedPower": {
      "value": 270000,
      "unit": "W"
    },
    "initialInternalResistance": {
      "cell": {
        "value": 0.8,
        "unit": "mOhm"
      },
      "pack": {
        "value": 45,
        "unit": "mOhm"
      }
    },
    "expectedLifetimeYears": 15,
    "expectedLifetimeCycles": 1500,
    "capacityThresholdForExhaustion": 80,
    "temperatureRangeIdleState": {
      "lower": -20,
      "upper": 50,
      "unit": "CEL"
    },
    "initialSelfDischargeRate": {
      "value": 2,
      "unit": "%/month"
    },
    "initialRoundTripEnergyEfficiency": 95,
    "extinguishingAgent": "Class D dry powder or CO2",
    "warrantyPeriodMonths": 96
  },
  "relatedDocument": [
    {
      "linkURL": "https://credentials.sample-vap-cab.example.com/dcc/battery-003",
      "linkName": "RBA VAP Certification \u2014 Sample Battery Factory",
      "mediaType": "application/ld+json",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dcc"
    },
    {
      "linkURL": "https://docs.sample-battery.example.com/dismantling/BAT-NMC811-75-manual.pdf",
      "linkName": "Dismantling and Disassembly Manual",
      "mediaType": "application/pdf",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dismantlingInfo"
    },
    {
      "linkURL": "https://docs.sample-battery.example.com/due-diligence/2025-report.pdf",
      "linkName": "Supply Chain Due Diligence Report 2025",
      "mediaType": "application/pdf",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dueDiligenceReport"
    },
    {
      "linkURL": "https://docs.sample-battery.example.com/carbon-footprint/BAT-NMC811-75-study.pdf",
      "linkName": "Carbon Footprint Study \u2014 75 kWh Battery Pack",
      "mediaType": "application/pdf",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/carbonFootprintStudy"
    },
    {
      "linkURL": "https://docs.sample-battery.example.com/spare-parts/BAT-NMC811-75.html",
      "linkName": "Spare Parts and Service Information",
      "mediaType": "text/html",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/sparePartsInfo"
    },
    {
      "linkURL": "https://docs.sample-battery.example.com/safety/BAT-NMC811-75-measures.pdf",
      "linkName": "Safety Measures",
      "mediaType": "application/pdf",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/safetyMeasures"
    },
    {
      "linkURL": "https://docs.sample-battery.example.com/end-of-life/battery-collection-guidance.pdf",
      "linkName": "Battery Collection and End-of-Life Treatment Guidance",
      "mediaType": "application/pdf",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/endOfLifeInfo"
    },
    {
      "linkURL": "https://docs.sample-battery.example.com/conformity/eu-doc-BAT-NMC811-75.pdf",
      "linkName": "EU Declaration of Conformity",
      "mediaType": "application/pdf",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/euDeclarationOfConformity"
    }
  ],
  "relatedParty": [
    {
      "role": "manufacturer",
      "party": {
        "id": "did:web:sample-battery.example.com",
        "name": "Sample Battery Mfg GmbH",
        "registeredId": "BAT-001",
        "idScheme": {
          "id": "https://sample-register.example.com",
          "name": "Sample Commercial Register"
        },
        "registrationCountry": {
          "countryCode": "DE",
          "countryName": "Germany"
        }
      }
    }
  ],
  "producedAtFacility": {
    "id": "https://facility-register.example.com/fac-003",
    "name": "Sample Battery Factory",
    "registeredId": "fac-003",
    "idScheme": {
      "id": "https://facility-register.example.com",
      "name": "UNTP Sample Facility Register"
    }
  },
  "productionDate": "2025-03-01",
  "countryOfProduction": {
    "countryCode": "DE",
    "countryName": "Germany"
  },
  "dimensions": {
    "weight": {
      "value": 450,
      "unit": "KGM"
    },
    "length": {
      "value": 2100,
      "unit": "MMT"
    },
    "width": {
      "value": 1500,
      "unit": "MMT"
    },
    "height": {
      "value": 150,
      "unit": "MMT"
    }
  },
  "materialProvenance": [
    {
      "name": "Copper cathode",
      "originCountry": {
        "countryCode": "JP",
        "countryName": "Japan"
      },
      "materialType": {
        "code": "41521",
        "name": "Unwrought copper",
        "definition": "Copper, unrefined; copper anodes for electrolytic refining; refined copper and copper alloys, unwrought.",
        "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
        "schemeName": "UN Central Product Classification (CPC)"
      },
      "massFraction": 0.08,
      "mass": {
        "value": 36,
        "unit": "KGM"
      },
      "recycledMassFraction": 0.12,
      "hazardous": false
    },
    {
      "name": "Cobalt sulphate",
      "originCountry": {
        "countryCode": "CD",
        "countryName": "Congo (Democratic Republic of the)"
      },
      "materialType": {
        "code": "14210",
        "name": "Cobalt ores and concentrates",
        "definition": "Cobalt ores and concentrates.",
        "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
        "schemeName": "UN Central Product Classification (CPC)"
      },
      "massFraction": 0.05,
      "mass": {
        "value": 22.5,
        "unit": "KGM"
      },
      "recycledMassFraction": 0.16,
      "hazardous": false
    },
    {
      "name": "Lithium carbonate",
      "originCountry": {
        "countryCode": "CL",
        "countryName": "Chile"
      },
      "materialType": {
        "code": "14290",
        "name": "Other non-ferrous metal ores and concentrates",
        "definition": "Lithium, beryllium, and other non-ferrous metal ores and concentrates.",
        "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
        "schemeName": "UN Central Product Classification (CPC)"
      },
      "massFraction": 0.12,
      "mass": {
        "value": 54,
        "unit": "KGM"
      },
      "recycledMassFraction": 0.06,
      "hazardous": false
    },
    {
      "name": "Nickel sulphate",
      "originCountry": {
        "countryCode": "ID",
        "countryName": "Indonesia"
      },
      "materialType": {
        "code": "14230",
        "name": "Nickel ores and concentrates",
        "definition": "Nickel ores and concentrates.",
        "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
        "schemeName": "UN Central Product Classification (CPC)"
      },
      "massFraction": 0.35,
      "mass": {
        "value": 157.5,
        "unit": "KGM"
      },
      "recycledMassFraction": 0.08,
      "hazardous": false
    },
    {
      "name": "Graphite (anode material)",
      "originCountry": {
        "countryCode": "MZ",
        "countryName": "Mozambique"
      },
      "materialType": {
        "code": "15310",
        "name": "Natural graphite",
        "definition": "Natural graphite.",
        "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
        "schemeName": "UN Central Product Classification (CPC)"
      },
      "massFraction": 0.18,
      "mass": {
        "value": 81,
        "unit": "KGM"
      },
      "recycledMassFraction": 0,
      "hazardous": false
    },
    {
      "name": "Other components (electrolyte, separator, casing, BMS)",
      "originCountry": {
        "countryCode": "DE",
        "countryName": "Germany"
      },
      "materialType": {
        "code": "46410",
        "name": "Primary cells and primary batteries",
        "definition": "Primary cells and primary batteries and parts thereof.",
        "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
        "schemeName": "UN Central Product Classification (CPC)"
      },
      "massFraction": 0.22,
      "mass": {
        "value": 99,
        "unit": "KGM"
      },
      "recycledMassFraction": 0.25,
      "hazardous": false
    }
  ],
  "packaging": {
    "description": "Reinforced steel transit crate with foam inserts",
    "dimensions": {
      "weight": {
        "value": 35,
        "unit": "KGM"
      },
      "length": {
        "value": 2300,
        "unit": "MMT"
      },
      "width": {
        "value": 1700,
        "unit": "MMT"
      },
      "height": {
        "value": 350,
        "unit": "MMT"
      }
    },
    "materialUsed": [
      {
        "name": "Steel crate",
        "originCountry": {
          "countryCode": "DE",
          "countryName": "Germany"
        },
        "materialType": {
          "code": "41211",
          "name": "Flat-rolled products of iron or non-alloy steel",
          "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
          "schemeName": "UN Central Product Classification (CPC)"
        },
        "massFraction": 0.85,
        "recycledMassFraction": 0.7,
        "hazardous": false
      }
    ]
  },
  "productLabel": [
    {
      "name": "CE Marking",
      "description": "EU conformity marking for the battery pack",
      "imageData": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
      "mediaType": "image/png"
    },
    {
      "name": "Separate Collection Symbol",
      "description": "Crossed-out wheeled bin indicating separate collection requirement per EU Battery Regulation Article 13",
      "imageData": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
      "mediaType": "image/png"
    },
    {
      "name": "Carbon Footprint Performance Class",
      "description": "Battery carbon footprint class label (Class B) per EU Battery Regulation Article 7",
      "imageData": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
      "mediaType": "image/png"
    }
  ],
  "performanceClaim": [
    {
      "id": "https://sample-battery.example.com/claims/battery-carbon-2025",
      "name": "Battery Carbon Footprint",
      "description": "Cradle-to-gate carbon footprint of the 75 kWh battery pack per kWh of capacity, covering all lifecycle stages as required by EU Battery Regulation Article 7.",
      "referenceRegulation": [
        {
          "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
          "name": "EU Battery Regulation (EU) 2023/1542"
        }
      ],
      "referenceCriteria": [
        {
          "id": "https://sample-scheme.responsiblebusiness.org/criteria/ghg-reporting/v8",
          "name": "GHG Emissions Reporting (RBA Code of Conduct Section C.1)"
        }
      ],
      "claimDate": "2025-03-01",
      "claimedPerformance": [
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/product-carbon-footprint",
            "name": "Product Carbon Footprint"
          },
          "measure": {
            "value": 61,
            "unit": "KGM"
          },
          "score": {
            "code": "B",
            "rank": 2,
            "definition": "Carbon footprint performance class B per EU Battery Regulation"
          }
        }
      ],
      "evidence": [
        {
          "linkURL": "https://credentials.sample-cab.example.com/dcc/carbon-verification-bat-75kwh",
          "linkName": "Carbon Footprint Verification \u2014 Sample CAB",
          "mediaType": "application/ld+json",
          "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dcc"
        }
      ],
      "conformityTopic": [
        {
          "id": "https://vocabulary.uncefact.org/conformity-topic/greenhouse-gas-emissions",
          "name": "Greenhouse Gas Emissions"
        }
      ]
    },
    {
      "id": "https://sample-battery.example.com/claims/battery-recycled-2025",
      "name": "Recycled Content \u2014 Battery Pack",
      "description": "Recycled content percentages for critical raw materials (cobalt, lithium, nickel, lead) as required by EU Battery Regulation Article 8.",
      "referenceRegulation": [
        {
          "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
          "name": "EU Battery Regulation (EU) 2023/1542"
        }
      ],
      "referenceCriteria": [
        {
          "id": "https://sample-scheme.responsiblebusiness.org/criteria/recycled-content/v8",
          "name": "Recycled Content Requirements (RBA Code of Conduct Section C.5)"
        }
      ],
      "claimDate": "2025-03-01",
      "claimedPerformance": [
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
            "name": "Recycled Content Percentage"
          },
          "measure": {
            "value": 16,
            "unit": "P1"
          }
        },
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
            "name": "Cobalt Recycled Content"
          },
          "measure": {
            "value": 16,
            "unit": "P1"
          }
        },
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
            "name": "Lithium Recycled Content"
          },
          "measure": {
            "value": 6,
            "unit": "P1"
          }
        },
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
            "name": "Nickel Recycled Content"
          },
          "measure": {
            "value": 8,
            "unit": "P1"
          }
        }
      ],
      "conformityTopic": [
        {
          "id": "https://vocabulary.uncefact.org/conformity-topic/recycled-material-integration",
          "name": "Recycled Material Integration"
        }
      ]
    },
    {
      "id": "https://sample-battery.example.com/claims/battery-efficiency-2025",
      "name": "Round Trip Energy Efficiency",
      "description": "Initial round trip energy efficiency and projected efficiency at 50% of cycle-life.",
      "referenceRegulation": [
        {
          "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
          "name": "EU Battery Regulation (EU) 2023/1542"
        }
      ],
      "referenceCriteria": [
        {
          "id": "https://sample-scheme.responsiblebusiness.org/criteria/energy-efficiency/v8",
          "name": "Energy Efficiency (RBA Code of Conduct Section C.3)"
        }
      ],
      "claimDate": "2025-03-01",
      "claimedPerformance": [
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/energy-intensity",
            "name": "Initial Round Trip Energy Efficiency"
          },
          "measure": {
            "value": 95,
            "unit": "P1"
          }
        },
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/energy-intensity",
            "name": "Round Trip Energy Efficiency at 50% Cycle-life"
          },
          "measure": {
            "value": 90,
            "unit": "P1"
          }
        }
      ],
      "conformityTopic": [
        {
          "id": "https://vocabulary.uncefact.org/conformity-topic/energy-optimization",
          "name": "Energy Optimization"
        }
      ]
    },
    {
      "id": "https://sample-battery.example.com/claims/battery-due-diligence-2025",
      "name": "Ethical Material Sourcing",
      "description": "Compliance with supply chain due diligence obligations under EU Battery Regulation Articles 48-52 and OECD Due Diligence Guidance for Responsible Supply Chains of Minerals.",
      "referenceRegulation": [
        {
          "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
          "name": "EU Battery Regulation (EU) 2023/1542"
        }
      ],
      "referenceStandard": [
        {
          "id": "https://www.oecd.org/corporate/mne/mining.htm",
          "name": "OECD Due Diligence Guidance for Responsible Supply Chains of Minerals"
        }
      ],
      "referenceCriteria": [
        {
          "id": "https://sample-scheme.responsiblebusiness.org/criteria/responsible-minerals/v8",
          "name": "Responsible Minerals Sourcing (RBA Code of Conduct Section C.7)"
        }
      ],
      "claimDate": "2025-03-01",
      "claimedPerformance": [
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/supplier-due-diligence-coverage",
            "name": "Supplier Due Diligence Coverage"
          },
          "score": {
            "code": "compliant",
            "rank": 1,
            "definition": "Fully compliant with due diligence obligations"
          }
        }
      ],
      "evidence": [
        {
          "linkURL": "https://credentials.sample-cab.example.com/dcc/due-diligence-bat-2025",
          "linkName": "Third-party Due Diligence Assurance \u2014 Sample CAB",
          "mediaType": "application/ld+json",
          "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dcc"
        }
      ],
      "conformityTopic": [
        {
          "id": "https://vocabulary.uncefact.org/conformity-topic/ethical-material-sourcing",
          "name": "Ethical Material Sourcing"
        }
      ]
    }
  ]
}
```

</details>

#### Product NGSI-v2 normalized Example

Here is an example of a Product in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "https://id.sample-battery.example.com/product/bat-75kwh-2025",
  "type": "Product",
  "dateCreated": {
    "type": "DateTime",
    "value": "2025-03-01T00:00:00Z"
  },
  "dateModified": {
    "type": "DateTime",
    "value": "2025-03-01T00:00:00Z"
  },
  "source": {
    "type": "URL",
    "value": "https://opensource.unicc.org/un/unece/uncefact/spec-untp (artefacts/samples/v0.8.0/dpp/DigitalProductPassport_battery_instance.json)"
  },
  "dataProvider": {
    "type": "Text",
    "value": "UNTP sample data (illustrative)"
  },
  "name": {
    "type": "Text",
    "value": "75 kWh Li-ion Battery Pack"
  },
  "description": {
    "type": "Text",
    "value": "75 kWh NMC 811 lithium-ion battery pack for electric vehicle applications. Assembled at the Sample Battery Factory in Salzgitter, Germany. Energy density 166 Wh/kg, designed for 1500+ charge cycles."
  },
  "idScheme": {
    "type": "StructuredValue",
    "value": {
      "id": "https://id.sample-battery.example.com",
      "name": "Sample Product Identifier Scheme"
    }
  },
  "modelNumber": {
    "type": "Text",
    "value": "BAT-NMC811-75"
  },
  "batchNumber": {
    "type": "Text",
    "value": "2025-SZG-0342"
  },
  "itemNumber": {
    "type": "Text",
    "value": "BAT-75-2025-00471"
  },
  "idGranularity": {
    "type": "Text",
    "value": "item"
  },
  "productCategory": {
    "type": "StructuredValue",
    "value": [
      {
        "code": "46410",
        "name": "Primary cells and primary batteries",
        "definition": "Primary cells and primary batteries and parts thereof.",
        "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
        "schemeName": "UN Central Product Classification (CPC)"
      }
    ]
  },
  "characteristics": {
    "type": "StructuredValue",
    "value": {
      "batteryChemistry": "NMC 811 (LiNi0.8Mn0.1Co0.1O2)",
      "batteryCategory": "EV",
      "ratedCapacity": {
        "value": 150,
        "unit": "Ah"
      },
      "certifiedUsableEnergy": {
        "value": 75,
        "unit": "kWh"
      },
      "nominalVoltage": {
        "value": 400,
        "unit": "V"
      },
      "minimumVoltage": {
        "value": 280,
        "unit": "V"
      },
      "maximumVoltage": {
        "value": 450,
        "unit": "V"
      },
      "originalPowerCapability": {
        "value": 250000,
        "unit": "W"
      },
      "maximumPermittedPower": {
        "value": 270000,
        "unit": "W"
      },
      "initialInternalResistance": {
        "cell": {
          "value": 0.8,
          "unit": "mOhm"
        },
        "pack": {
          "value": 45,
          "unit": "mOhm"
        }
      },
      "expectedLifetimeYears": 15,
      "expectedLifetimeCycles": 1500,
      "capacityThresholdForExhaustion": 80,
      "temperatureRangeIdleState": {
        "lower": -20,
        "upper": 50,
        "unit": "CEL"
      },
      "initialSelfDischargeRate": {
        "value": 2,
        "unit": "%/month"
      },
      "initialRoundTripEnergyEfficiency": 95,
      "extinguishingAgent": "Class D dry powder or CO2",
      "warrantyPeriodMonths": 96
    }
  },
  "relatedDocument": {
    "type": "StructuredValue",
    "value": [
      {
        "linkURL": "https://credentials.sample-vap-cab.example.com/dcc/battery-003",
        "linkName": "RBA VAP Certification — Sample Battery Factory",
        "mediaType": "application/ld+json",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dcc"
      },
      {
        "linkURL": "https://docs.sample-battery.example.com/dismantling/BAT-NMC811-75-manual.pdf",
        "linkName": "Dismantling and Disassembly Manual",
        "mediaType": "application/pdf",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dismantlingInfo"
      },
      {
        "linkURL": "https://docs.sample-battery.example.com/due-diligence/2025-report.pdf",
        "linkName": "Supply Chain Due Diligence Report 2025",
        "mediaType": "application/pdf",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dueDiligenceReport"
      },
      {
        "linkURL": "https://docs.sample-battery.example.com/carbon-footprint/BAT-NMC811-75-study.pdf",
        "linkName": "Carbon Footprint Study — 75 kWh Battery Pack",
        "mediaType": "application/pdf",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/carbonFootprintStudy"
      },
      {
        "linkURL": "https://docs.sample-battery.example.com/spare-parts/BAT-NMC811-75.html",
        "linkName": "Spare Parts and Service Information",
        "mediaType": "text/html",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/sparePartsInfo"
      },
      {
        "linkURL": "https://docs.sample-battery.example.com/safety/BAT-NMC811-75-measures.pdf",
        "linkName": "Safety Measures",
        "mediaType": "application/pdf",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/safetyMeasures"
      },
      {
        "linkURL": "https://docs.sample-battery.example.com/end-of-life/battery-collection-guidance.pdf",
        "linkName": "Battery Collection and End-of-Life Treatment Guidance",
        "mediaType": "application/pdf",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/endOfLifeInfo"
      },
      {
        "linkURL": "https://docs.sample-battery.example.com/conformity/eu-doc-BAT-NMC811-75.pdf",
        "linkName": "EU Declaration of Conformity",
        "mediaType": "application/pdf",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/euDeclarationOfConformity"
      }
    ]
  },
  "relatedParty": {
    "type": "StructuredValue",
    "value": [
      {
        "role": "manufacturer",
        "party": {
          "id": "did:web:sample-battery.example.com",
          "name": "Sample Battery Mfg GmbH",
          "registeredId": "BAT-001",
          "idScheme": {
            "id": "https://sample-register.example.com",
            "name": "Sample Commercial Register"
          },
          "registrationCountry": {
            "countryCode": "DE",
            "countryName": "Germany"
          }
        }
      }
    ]
  },
  "producedAtFacility": {
    "type": "StructuredValue",
    "value": {
      "id": "https://facility-register.example.com/fac-003",
      "name": "Sample Battery Factory",
      "registeredId": "fac-003",
      "idScheme": {
        "id": "https://facility-register.example.com",
        "name": "UNTP Sample Facility Register"
      }
    }
  },
  "productionDate": {
    "type": "DateTime",
    "value": "2025-03-01"
  },
  "countryOfProduction": {
    "type": "StructuredValue",
    "value": {
      "countryCode": "DE",
      "countryName": "Germany"
    }
  },
  "dimensions": {
    "type": "StructuredValue",
    "value": {
      "weight": {
        "value": 450,
        "unit": "KGM"
      },
      "length": {
        "value": 2100,
        "unit": "MMT"
      },
      "width": {
        "value": 1500,
        "unit": "MMT"
      },
      "height": {
        "value": 150,
        "unit": "MMT"
      }
    }
  },
  "materialProvenance": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "Copper cathode",
        "originCountry": {
          "countryCode": "JP",
          "countryName": "Japan"
        },
        "materialType": {
          "code": "41521",
          "name": "Unwrought copper",
          "definition": "Copper, unrefined; copper anodes for electrolytic refining; refined copper and copper alloys, unwrought.",
          "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
          "schemeName": "UN Central Product Classification (CPC)"
        },
        "massFraction": 0.08,
        "mass": {
          "value": 36,
          "unit": "KGM"
        },
        "recycledMassFraction": 0.12,
        "hazardous": false
      },
      {
        "name": "Cobalt sulphate",
        "originCountry": {
          "countryCode": "CD",
          "countryName": "Congo (Democratic Republic of the)"
        },
        "materialType": {
          "code": "14210",
          "name": "Cobalt ores and concentrates",
          "definition": "Cobalt ores and concentrates.",
          "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
          "schemeName": "UN Central Product Classification (CPC)"
        },
        "massFraction": 0.05,
        "mass": {
          "value": 22.5,
          "unit": "KGM"
        },
        "recycledMassFraction": 0.16,
        "hazardous": false
      },
      {
        "name": "Lithium carbonate",
        "originCountry": {
          "countryCode": "CL",
          "countryName": "Chile"
        },
        "materialType": {
          "code": "14290",
          "name": "Other non-ferrous metal ores and concentrates",
          "definition": "Lithium, beryllium, and other non-ferrous metal ores and concentrates.",
          "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
          "schemeName": "UN Central Product Classification (CPC)"
        },
        "massFraction": 0.12,
        "mass": {
          "value": 54,
          "unit": "KGM"
        },
        "recycledMassFraction": 0.06,
        "hazardous": false
      },
      {
        "name": "Nickel sulphate",
        "originCountry": {
          "countryCode": "ID",
          "countryName": "Indonesia"
        },
        "materialType": {
          "code": "14230",
          "name": "Nickel ores and concentrates",
          "definition": "Nickel ores and concentrates.",
          "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
          "schemeName": "UN Central Product Classification (CPC)"
        },
        "massFraction": 0.35,
        "mass": {
          "value": 157.5,
          "unit": "KGM"
        },
        "recycledMassFraction": 0.08,
        "hazardous": false
      },
      {
        "name": "Graphite (anode material)",
        "originCountry": {
          "countryCode": "MZ",
          "countryName": "Mozambique"
        },
        "materialType": {
          "code": "15310",
          "name": "Natural graphite",
          "definition": "Natural graphite.",
          "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
          "schemeName": "UN Central Product Classification (CPC)"
        },
        "massFraction": 0.18,
        "mass": {
          "value": 81,
          "unit": "KGM"
        },
        "recycledMassFraction": 0,
        "hazardous": false
      },
      {
        "name": "Other components (electrolyte, separator, casing, BMS)",
        "originCountry": {
          "countryCode": "DE",
          "countryName": "Germany"
        },
        "materialType": {
          "code": "46410",
          "name": "Primary cells and primary batteries",
          "definition": "Primary cells and primary batteries and parts thereof.",
          "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
          "schemeName": "UN Central Product Classification (CPC)"
        },
        "massFraction": 0.22,
        "mass": {
          "value": 99,
          "unit": "KGM"
        },
        "recycledMassFraction": 0.25,
        "hazardous": false
      }
    ]
  },
  "packaging": {
    "type": "StructuredValue",
    "value": {
      "description": "Reinforced steel transit crate with foam inserts",
      "dimensions": {
        "weight": {
          "value": 35,
          "unit": "KGM"
        },
        "length": {
          "value": 2300,
          "unit": "MMT"
        },
        "width": {
          "value": 1700,
          "unit": "MMT"
        },
        "height": {
          "value": 350,
          "unit": "MMT"
        }
      },
      "materialUsed": [
        {
          "name": "Steel crate",
          "originCountry": {
            "countryCode": "DE",
            "countryName": "Germany"
          },
          "materialType": {
            "code": "41211",
            "name": "Flat-rolled products of iron or non-alloy steel",
            "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
            "schemeName": "UN Central Product Classification (CPC)"
          },
          "massFraction": 0.85,
          "recycledMassFraction": 0.7,
          "hazardous": false
        }
      ]
    }
  },
  "productLabel": {
    "type": "StructuredValue",
    "value": [
      {
        "name": "CE Marking",
        "description": "EU conformity marking for the battery pack",
        "imageData": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
        "mediaType": "image/png"
      },
      {
        "name": "Separate Collection Symbol",
        "description": "Crossed-out wheeled bin indicating separate collection requirement per EU Battery Regulation Article 13",
        "imageData": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
        "mediaType": "image/png"
      },
      {
        "name": "Carbon Footprint Performance Class",
        "description": "Battery carbon footprint class label (Class B) per EU Battery Regulation Article 7",
        "imageData": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
        "mediaType": "image/png"
      }
    ]
  },
  "performanceClaim": {
    "type": "StructuredValue",
    "value": [
      {
        "id": "https://sample-battery.example.com/claims/battery-carbon-2025",
        "name": "Battery Carbon Footprint",
        "description": "Cradle-to-gate carbon footprint of the 75 kWh battery pack per kWh of capacity, covering all lifecycle stages as required by EU Battery Regulation Article 7.",
        "referenceRegulation": [
          {
            "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
            "name": "EU Battery Regulation (EU) 2023/1542"
          }
        ],
        "referenceCriteria": [
          {
            "id": "https://sample-scheme.responsiblebusiness.org/criteria/ghg-reporting/v8",
            "name": "GHG Emissions Reporting (RBA Code of Conduct Section C.1)"
          }
        ],
        "claimDate": "2025-03-01",
        "claimedPerformance": [
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/product-carbon-footprint",
              "name": "Product Carbon Footprint"
            },
            "measure": {
              "value": 61,
              "unit": "KGM"
            },
            "score": {
              "code": "B",
              "rank": 2,
              "definition": "Carbon footprint performance class B per EU Battery Regulation"
            }
          }
        ],
        "evidence": [
          {
            "linkURL": "https://credentials.sample-cab.example.com/dcc/carbon-verification-bat-75kwh",
            "linkName": "Carbon Footprint Verification — Sample CAB",
            "mediaType": "application/ld+json",
            "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dcc"
          }
        ],
        "conformityTopic": [
          {
            "id": "https://vocabulary.uncefact.org/conformity-topic/greenhouse-gas-emissions",
            "name": "Greenhouse Gas Emissions"
          }
        ]
      },
      {
        "id": "https://sample-battery.example.com/claims/battery-recycled-2025",
        "name": "Recycled Content — Battery Pack",
        "description": "Recycled content percentages for critical raw materials (cobalt, lithium, nickel, lead) as required by EU Battery Regulation Article 8.",
        "referenceRegulation": [
          {
            "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
            "name": "EU Battery Regulation (EU) 2023/1542"
          }
        ],
        "referenceCriteria": [
          {
            "id": "https://sample-scheme.responsiblebusiness.org/criteria/recycled-content/v8",
            "name": "Recycled Content Requirements (RBA Code of Conduct Section C.5)"
          }
        ],
        "claimDate": "2025-03-01",
        "claimedPerformance": [
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
              "name": "Recycled Content Percentage"
            },
            "measure": {
              "value": 16,
              "unit": "P1"
            }
          },
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
              "name": "Cobalt Recycled Content"
            },
            "measure": {
              "value": 16,
              "unit": "P1"
            }
          },
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
              "name": "Lithium Recycled Content"
            },
            "measure": {
              "value": 6,
              "unit": "P1"
            }
          },
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
              "name": "Nickel Recycled Content"
            },
            "measure": {
              "value": 8,
              "unit": "P1"
            }
          }
        ],
        "conformityTopic": [
          {
            "id": "https://vocabulary.uncefact.org/conformity-topic/recycled-material-integration",
            "name": "Recycled Material Integration"
          }
        ]
      },
      {
        "id": "https://sample-battery.example.com/claims/battery-efficiency-2025",
        "name": "Round Trip Energy Efficiency",
        "description": "Initial round trip energy efficiency and projected efficiency at 50% of cycle-life.",
        "referenceRegulation": [
          {
            "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
            "name": "EU Battery Regulation (EU) 2023/1542"
          }
        ],
        "referenceCriteria": [
          {
            "id": "https://sample-scheme.responsiblebusiness.org/criteria/energy-efficiency/v8",
            "name": "Energy Efficiency (RBA Code of Conduct Section C.3)"
          }
        ],
        "claimDate": "2025-03-01",
        "claimedPerformance": [
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/energy-intensity",
              "name": "Initial Round Trip Energy Efficiency"
            },
            "measure": {
              "value": 95,
              "unit": "P1"
            }
          },
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/energy-intensity",
              "name": "Round Trip Energy Efficiency at 50% Cycle-life"
            },
            "measure": {
              "value": 90,
              "unit": "P1"
            }
          }
        ],
        "conformityTopic": [
          {
            "id": "https://vocabulary.uncefact.org/conformity-topic/energy-optimization",
            "name": "Energy Optimization"
          }
        ]
      },
      {
        "id": "https://sample-battery.example.com/claims/battery-due-diligence-2025",
        "name": "Ethical Material Sourcing",
        "description": "Compliance with supply chain due diligence obligations under EU Battery Regulation Articles 48-52 and OECD Due Diligence Guidance for Responsible Supply Chains of Minerals.",
        "referenceRegulation": [
          {
            "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
            "name": "EU Battery Regulation (EU) 2023/1542"
          }
        ],
        "referenceStandard": [
          {
            "id": "https://www.oecd.org/corporate/mne/mining.htm",
            "name": "OECD Due Diligence Guidance for Responsible Supply Chains of Minerals"
          }
        ],
        "referenceCriteria": [
          {
            "id": "https://sample-scheme.responsiblebusiness.org/criteria/responsible-minerals/v8",
            "name": "Responsible Minerals Sourcing (RBA Code of Conduct Section C.7)"
          }
        ],
        "claimDate": "2025-03-01",
        "claimedPerformance": [
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/supplier-due-diligence-coverage",
              "name": "Supplier Due Diligence Coverage"
            },
            "score": {
              "code": "compliant",
              "rank": 1,
              "definition": "Fully compliant with due diligence obligations"
            }
          }
        ],
        "evidence": [
          {
            "linkURL": "https://credentials.sample-cab.example.com/dcc/due-diligence-bat-2025",
            "linkName": "Third-party Due Diligence Assurance — Sample CAB",
            "mediaType": "application/ld+json",
            "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dcc"
          }
        ],
        "conformityTopic": [
          {
            "id": "https://vocabulary.uncefact.org/conformity-topic/ethical-material-sourcing",
            "name": "Ethical Material Sourcing"
          }
        ]
      }
    ]
  }
}
```

</details>

#### Product NGSI-LD key-values Example

Here is an example of a Product in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "https://id.sample-battery.example.com/product/bat-75kwh-2025",
  "type": "Product",
  "dateCreated": "2025-03-01T00:00:00Z",
  "dateModified": "2025-03-01T00:00:00Z",
  "source": "https://opensource.unicc.org/un/unece/uncefact/spec-untp (artefacts/samples/v0.8.0/dpp/DigitalProductPassport_battery_instance.json)",
  "dataProvider": "UNTP sample data (illustrative)",
  "name": "75 kWh Li-ion Battery Pack",
  "description": "75 kWh NMC 811 lithium-ion battery pack for electric vehicle applications. Assembled at the Sample Battery Factory in Salzgitter, Germany. Energy density 166 Wh/kg, designed for 1500+ charge cycles.",
  "idScheme": {
    "id": "https://id.sample-battery.example.com",
    "name": "Sample Product Identifier Scheme"
  },
  "modelNumber": "BAT-NMC811-75",
  "batchNumber": "2025-SZG-0342",
  "itemNumber": "BAT-75-2025-00471",
  "idGranularity": "item",
  "productCategory": [
    {
      "code": "46410",
      "name": "Primary cells and primary batteries",
      "definition": "Primary cells and primary batteries and parts thereof.",
      "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
      "schemeName": "UN Central Product Classification (CPC)"
    }
  ],
  "characteristics": {
    "batteryChemistry": "NMC 811 (LiNi0.8Mn0.1Co0.1O2)",
    "batteryCategory": "EV",
    "ratedCapacity": {
      "value": 150,
      "unit": "Ah"
    },
    "certifiedUsableEnergy": {
      "value": 75,
      "unit": "kWh"
    },
    "nominalVoltage": {
      "value": 400,
      "unit": "V"
    },
    "minimumVoltage": {
      "value": 280,
      "unit": "V"
    },
    "maximumVoltage": {
      "value": 450,
      "unit": "V"
    },
    "originalPowerCapability": {
      "value": 250000,
      "unit": "W"
    },
    "maximumPermittedPower": {
      "value": 270000,
      "unit": "W"
    },
    "initialInternalResistance": {
      "cell": {
        "value": 0.8,
        "unit": "mOhm"
      },
      "pack": {
        "value": 45,
        "unit": "mOhm"
      }
    },
    "expectedLifetimeYears": 15,
    "expectedLifetimeCycles": 1500,
    "capacityThresholdForExhaustion": 80,
    "temperatureRangeIdleState": {
      "lower": -20,
      "upper": 50,
      "unit": "CEL"
    },
    "initialSelfDischargeRate": {
      "value": 2,
      "unit": "%/month"
    },
    "initialRoundTripEnergyEfficiency": 95,
    "extinguishingAgent": "Class D dry powder or CO2",
    "warrantyPeriodMonths": 96
  },
  "relatedDocument": [
    {
      "linkURL": "https://credentials.sample-vap-cab.example.com/dcc/battery-003",
      "linkName": "RBA VAP Certification — Sample Battery Factory",
      "mediaType": "application/ld+json",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dcc"
    },
    {
      "linkURL": "https://docs.sample-battery.example.com/dismantling/BAT-NMC811-75-manual.pdf",
      "linkName": "Dismantling and Disassembly Manual",
      "mediaType": "application/pdf",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dismantlingInfo"
    },
    {
      "linkURL": "https://docs.sample-battery.example.com/due-diligence/2025-report.pdf",
      "linkName": "Supply Chain Due Diligence Report 2025",
      "mediaType": "application/pdf",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dueDiligenceReport"
    },
    {
      "linkURL": "https://docs.sample-battery.example.com/carbon-footprint/BAT-NMC811-75-study.pdf",
      "linkName": "Carbon Footprint Study — 75 kWh Battery Pack",
      "mediaType": "application/pdf",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/carbonFootprintStudy"
    },
    {
      "linkURL": "https://docs.sample-battery.example.com/spare-parts/BAT-NMC811-75.html",
      "linkName": "Spare Parts and Service Information",
      "mediaType": "text/html",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/sparePartsInfo"
    },
    {
      "linkURL": "https://docs.sample-battery.example.com/safety/BAT-NMC811-75-measures.pdf",
      "linkName": "Safety Measures",
      "mediaType": "application/pdf",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/safetyMeasures"
    },
    {
      "linkURL": "https://docs.sample-battery.example.com/end-of-life/battery-collection-guidance.pdf",
      "linkName": "Battery Collection and End-of-Life Treatment Guidance",
      "mediaType": "application/pdf",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/endOfLifeInfo"
    },
    {
      "linkURL": "https://docs.sample-battery.example.com/conformity/eu-doc-BAT-NMC811-75.pdf",
      "linkName": "EU Declaration of Conformity",
      "mediaType": "application/pdf",
      "linkType": "https://test.uncefact.org/vocabulary/linkTypes/euDeclarationOfConformity"
    }
  ],
  "relatedParty": [
    {
      "role": "manufacturer",
      "party": {
        "id": "did:web:sample-battery.example.com",
        "name": "Sample Battery Mfg GmbH",
        "registeredId": "BAT-001",
        "idScheme": {
          "id": "https://sample-register.example.com",
          "name": "Sample Commercial Register"
        },
        "registrationCountry": {
          "countryCode": "DE",
          "countryName": "Germany"
        }
      }
    }
  ],
  "producedAtFacility": {
    "id": "https://facility-register.example.com/fac-003",
    "name": "Sample Battery Factory",
    "registeredId": "fac-003",
    "idScheme": {
      "id": "https://facility-register.example.com",
      "name": "UNTP Sample Facility Register"
    }
  },
  "productionDate": "2025-03-01",
  "countryOfProduction": {
    "countryCode": "DE",
    "countryName": "Germany"
  },
  "dimensions": {
    "weight": {
      "value": 450,
      "unit": "KGM"
    },
    "length": {
      "value": 2100,
      "unit": "MMT"
    },
    "width": {
      "value": 1500,
      "unit": "MMT"
    },
    "height": {
      "value": 150,
      "unit": "MMT"
    }
  },
  "materialProvenance": [
    {
      "name": "Copper cathode",
      "originCountry": {
        "countryCode": "JP",
        "countryName": "Japan"
      },
      "materialType": {
        "code": "41521",
        "name": "Unwrought copper",
        "definition": "Copper, unrefined; copper anodes for electrolytic refining; refined copper and copper alloys, unwrought.",
        "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
        "schemeName": "UN Central Product Classification (CPC)"
      },
      "massFraction": 0.08,
      "mass": {
        "value": 36,
        "unit": "KGM"
      },
      "recycledMassFraction": 0.12,
      "hazardous": false
    },
    {
      "name": "Cobalt sulphate",
      "originCountry": {
        "countryCode": "CD",
        "countryName": "Congo (Democratic Republic of the)"
      },
      "materialType": {
        "code": "14210",
        "name": "Cobalt ores and concentrates",
        "definition": "Cobalt ores and concentrates.",
        "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
        "schemeName": "UN Central Product Classification (CPC)"
      },
      "massFraction": 0.05,
      "mass": {
        "value": 22.5,
        "unit": "KGM"
      },
      "recycledMassFraction": 0.16,
      "hazardous": false
    },
    {
      "name": "Lithium carbonate",
      "originCountry": {
        "countryCode": "CL",
        "countryName": "Chile"
      },
      "materialType": {
        "code": "14290",
        "name": "Other non-ferrous metal ores and concentrates",
        "definition": "Lithium, beryllium, and other non-ferrous metal ores and concentrates.",
        "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
        "schemeName": "UN Central Product Classification (CPC)"
      },
      "massFraction": 0.12,
      "mass": {
        "value": 54,
        "unit": "KGM"
      },
      "recycledMassFraction": 0.06,
      "hazardous": false
    },
    {
      "name": "Nickel sulphate",
      "originCountry": {
        "countryCode": "ID",
        "countryName": "Indonesia"
      },
      "materialType": {
        "code": "14230",
        "name": "Nickel ores and concentrates",
        "definition": "Nickel ores and concentrates.",
        "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
        "schemeName": "UN Central Product Classification (CPC)"
      },
      "massFraction": 0.35,
      "mass": {
        "value": 157.5,
        "unit": "KGM"
      },
      "recycledMassFraction": 0.08,
      "hazardous": false
    },
    {
      "name": "Graphite (anode material)",
      "originCountry": {
        "countryCode": "MZ",
        "countryName": "Mozambique"
      },
      "materialType": {
        "code": "15310",
        "name": "Natural graphite",
        "definition": "Natural graphite.",
        "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
        "schemeName": "UN Central Product Classification (CPC)"
      },
      "massFraction": 0.18,
      "mass": {
        "value": 81,
        "unit": "KGM"
      },
      "recycledMassFraction": 0,
      "hazardous": false
    },
    {
      "name": "Other components (electrolyte, separator, casing, BMS)",
      "originCountry": {
        "countryCode": "DE",
        "countryName": "Germany"
      },
      "materialType": {
        "code": "46410",
        "name": "Primary cells and primary batteries",
        "definition": "Primary cells and primary batteries and parts thereof.",
        "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
        "schemeName": "UN Central Product Classification (CPC)"
      },
      "massFraction": 0.22,
      "mass": {
        "value": 99,
        "unit": "KGM"
      },
      "recycledMassFraction": 0.25,
      "hazardous": false
    }
  ],
  "packaging": {
    "description": "Reinforced steel transit crate with foam inserts",
    "dimensions": {
      "weight": {
        "value": 35,
        "unit": "KGM"
      },
      "length": {
        "value": 2300,
        "unit": "MMT"
      },
      "width": {
        "value": 1700,
        "unit": "MMT"
      },
      "height": {
        "value": 350,
        "unit": "MMT"
      }
    },
    "materialUsed": [
      {
        "name": "Steel crate",
        "originCountry": {
          "countryCode": "DE",
          "countryName": "Germany"
        },
        "materialType": {
          "code": "41211",
          "name": "Flat-rolled products of iron or non-alloy steel",
          "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
          "schemeName": "UN Central Product Classification (CPC)"
        },
        "massFraction": 0.85,
        "recycledMassFraction": 0.7,
        "hazardous": false
      }
    ]
  },
  "productLabel": [
    {
      "name": "CE Marking",
      "description": "EU conformity marking for the battery pack",
      "imageData": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
      "mediaType": "image/png"
    },
    {
      "name": "Separate Collection Symbol",
      "description": "Crossed-out wheeled bin indicating separate collection requirement per EU Battery Regulation Article 13",
      "imageData": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
      "mediaType": "image/png"
    },
    {
      "name": "Carbon Footprint Performance Class",
      "description": "Battery carbon footprint class label (Class B) per EU Battery Regulation Article 7",
      "imageData": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
      "mediaType": "image/png"
    }
  ],
  "performanceClaim": [
    {
      "id": "https://sample-battery.example.com/claims/battery-carbon-2025",
      "name": "Battery Carbon Footprint",
      "description": "Cradle-to-gate carbon footprint of the 75 kWh battery pack per kWh of capacity, covering all lifecycle stages as required by EU Battery Regulation Article 7.",
      "referenceRegulation": [
        {
          "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
          "name": "EU Battery Regulation (EU) 2023/1542"
        }
      ],
      "referenceCriteria": [
        {
          "id": "https://sample-scheme.responsiblebusiness.org/criteria/ghg-reporting/v8",
          "name": "GHG Emissions Reporting (RBA Code of Conduct Section C.1)"
        }
      ],
      "claimDate": "2025-03-01",
      "claimedPerformance": [
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/product-carbon-footprint",
            "name": "Product Carbon Footprint"
          },
          "measure": {
            "value": 61,
            "unit": "KGM"
          },
          "score": {
            "code": "B",
            "rank": 2,
            "definition": "Carbon footprint performance class B per EU Battery Regulation"
          }
        }
      ],
      "evidence": [
        {
          "linkURL": "https://credentials.sample-cab.example.com/dcc/carbon-verification-bat-75kwh",
          "linkName": "Carbon Footprint Verification — Sample CAB",
          "mediaType": "application/ld+json",
          "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dcc"
        }
      ],
      "conformityTopic": [
        {
          "id": "https://vocabulary.uncefact.org/conformity-topic/greenhouse-gas-emissions",
          "name": "Greenhouse Gas Emissions"
        }
      ]
    },
    {
      "id": "https://sample-battery.example.com/claims/battery-recycled-2025",
      "name": "Recycled Content — Battery Pack",
      "description": "Recycled content percentages for critical raw materials (cobalt, lithium, nickel, lead) as required by EU Battery Regulation Article 8.",
      "referenceRegulation": [
        {
          "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
          "name": "EU Battery Regulation (EU) 2023/1542"
        }
      ],
      "referenceCriteria": [
        {
          "id": "https://sample-scheme.responsiblebusiness.org/criteria/recycled-content/v8",
          "name": "Recycled Content Requirements (RBA Code of Conduct Section C.5)"
        }
      ],
      "claimDate": "2025-03-01",
      "claimedPerformance": [
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
            "name": "Recycled Content Percentage"
          },
          "measure": {
            "value": 16,
            "unit": "P1"
          }
        },
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
            "name": "Cobalt Recycled Content"
          },
          "measure": {
            "value": 16,
            "unit": "P1"
          }
        },
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
            "name": "Lithium Recycled Content"
          },
          "measure": {
            "value": 6,
            "unit": "P1"
          }
        },
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
            "name": "Nickel Recycled Content"
          },
          "measure": {
            "value": 8,
            "unit": "P1"
          }
        }
      ],
      "conformityTopic": [
        {
          "id": "https://vocabulary.uncefact.org/conformity-topic/recycled-material-integration",
          "name": "Recycled Material Integration"
        }
      ]
    },
    {
      "id": "https://sample-battery.example.com/claims/battery-efficiency-2025",
      "name": "Round Trip Energy Efficiency",
      "description": "Initial round trip energy efficiency and projected efficiency at 50% of cycle-life.",
      "referenceRegulation": [
        {
          "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
          "name": "EU Battery Regulation (EU) 2023/1542"
        }
      ],
      "referenceCriteria": [
        {
          "id": "https://sample-scheme.responsiblebusiness.org/criteria/energy-efficiency/v8",
          "name": "Energy Efficiency (RBA Code of Conduct Section C.3)"
        }
      ],
      "claimDate": "2025-03-01",
      "claimedPerformance": [
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/energy-intensity",
            "name": "Initial Round Trip Energy Efficiency"
          },
          "measure": {
            "value": 95,
            "unit": "P1"
          }
        },
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/energy-intensity",
            "name": "Round Trip Energy Efficiency at 50% Cycle-life"
          },
          "measure": {
            "value": 90,
            "unit": "P1"
          }
        }
      ],
      "conformityTopic": [
        {
          "id": "https://vocabulary.uncefact.org/conformity-topic/energy-optimization",
          "name": "Energy Optimization"
        }
      ]
    },
    {
      "id": "https://sample-battery.example.com/claims/battery-due-diligence-2025",
      "name": "Ethical Material Sourcing",
      "description": "Compliance with supply chain due diligence obligations under EU Battery Regulation Articles 48-52 and OECD Due Diligence Guidance for Responsible Supply Chains of Minerals.",
      "referenceRegulation": [
        {
          "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
          "name": "EU Battery Regulation (EU) 2023/1542"
        }
      ],
      "referenceStandard": [
        {
          "id": "https://www.oecd.org/corporate/mne/mining.htm",
          "name": "OECD Due Diligence Guidance for Responsible Supply Chains of Minerals"
        }
      ],
      "referenceCriteria": [
        {
          "id": "https://sample-scheme.responsiblebusiness.org/criteria/responsible-minerals/v8",
          "name": "Responsible Minerals Sourcing (RBA Code of Conduct Section C.7)"
        }
      ],
      "claimDate": "2025-03-01",
      "claimedPerformance": [
        {
          "metric": {
            "id": "https://vocabulary.uncefact.org/performance-metric/supplier-due-diligence-coverage",
            "name": "Supplier Due Diligence Coverage"
          },
          "score": {
            "code": "compliant",
            "rank": 1,
            "definition": "Fully compliant with due diligence obligations"
          }
        }
      ],
      "evidence": [
        {
          "linkURL": "https://credentials.sample-cab.example.com/dcc/due-diligence-bat-2025",
          "linkName": "Third-party Due Diligence Assurance — Sample CAB",
          "mediaType": "application/ld+json",
          "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dcc"
        }
      ],
      "conformityTopic": [
        {
          "id": "https://vocabulary.uncefact.org/conformity-topic/ethical-material-sourcing",
          "name": "Ethical Material Sourcing"
        }
      ]
    }
  ],
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/untp-v0.8.0/models/Product/context.jsonld"
  ]
}
```

</details>

#### Product NGSI-LD normalized Example

Here is an example of a Product in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "https://id.sample-battery.example.com/product/bat-75kwh-2025",
  "type": "Product",
  "dateCreated": {
    "type": "Property",
    "value": "2025-03-01T00:00:00Z"
  },
  "dateModified": {
    "type": "Property",
    "value": "2025-03-01T00:00:00Z"
  },
  "source": {
    "type": "Relationship",
    "object": "https://opensource.unicc.org/un/unece/uncefact/spec-untp (artefacts/samples/v0.8.0/dpp/DigitalProductPassport_battery_instance.json)"
  },
  "dataProvider": {
    "type": "Property",
    "value": "UNTP sample data (illustrative)"
  },
  "name": {
    "type": "Property",
    "value": "75 kWh Li-ion Battery Pack"
  },
  "description": {
    "type": "Property",
    "value": "75 kWh NMC 811 lithium-ion battery pack for electric vehicle applications. Assembled at the Sample Battery Factory in Salzgitter, Germany. Energy density 166 Wh/kg, designed for 1500+ charge cycles."
  },
  "idScheme": {
    "type": "Property",
    "value": {
      "id": "https://id.sample-battery.example.com",
      "name": "Sample Product Identifier Scheme"
    }
  },
  "modelNumber": {
    "type": "Property",
    "value": "BAT-NMC811-75"
  },
  "batchNumber": {
    "type": "Property",
    "value": "2025-SZG-0342"
  },
  "itemNumber": {
    "type": "Property",
    "value": "BAT-75-2025-00471"
  },
  "idGranularity": {
    "type": "Property",
    "value": "item"
  },
  "productCategory": {
    "type": "Property",
    "value": [
      {
        "code": "46410",
        "name": "Primary cells and primary batteries",
        "definition": "Primary cells and primary batteries and parts thereof.",
        "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
        "schemeName": "UN Central Product Classification (CPC)"
      }
    ]
  },
  "characteristics": {
    "type": "Property",
    "value": {
      "batteryChemistry": "NMC 811 (LiNi0.8Mn0.1Co0.1O2)",
      "batteryCategory": "EV",
      "ratedCapacity": {
        "value": 150,
        "unit": "Ah"
      },
      "certifiedUsableEnergy": {
        "value": 75,
        "unit": "kWh"
      },
      "nominalVoltage": {
        "value": 400,
        "unit": "V"
      },
      "minimumVoltage": {
        "value": 280,
        "unit": "V"
      },
      "maximumVoltage": {
        "value": 450,
        "unit": "V"
      },
      "originalPowerCapability": {
        "value": 250000,
        "unit": "W"
      },
      "maximumPermittedPower": {
        "value": 270000,
        "unit": "W"
      },
      "initialInternalResistance": {
        "cell": {
          "value": 0.8,
          "unit": "mOhm"
        },
        "pack": {
          "value": 45,
          "unit": "mOhm"
        }
      },
      "expectedLifetimeYears": 15,
      "expectedLifetimeCycles": 1500,
      "capacityThresholdForExhaustion": 80,
      "temperatureRangeIdleState": {
        "lower": -20,
        "upper": 50,
        "unit": "CEL"
      },
      "initialSelfDischargeRate": {
        "value": 2,
        "unit": "%/month"
      },
      "initialRoundTripEnergyEfficiency": 95,
      "extinguishingAgent": "Class D dry powder or CO2",
      "warrantyPeriodMonths": 96
    }
  },
  "relatedDocument": {
    "type": "Property",
    "value": [
      {
        "linkURL": "https://credentials.sample-vap-cab.example.com/dcc/battery-003",
        "linkName": "RBA VAP Certification — Sample Battery Factory",
        "mediaType": "application/ld+json",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dcc"
      },
      {
        "linkURL": "https://docs.sample-battery.example.com/dismantling/BAT-NMC811-75-manual.pdf",
        "linkName": "Dismantling and Disassembly Manual",
        "mediaType": "application/pdf",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dismantlingInfo"
      },
      {
        "linkURL": "https://docs.sample-battery.example.com/due-diligence/2025-report.pdf",
        "linkName": "Supply Chain Due Diligence Report 2025",
        "mediaType": "application/pdf",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dueDiligenceReport"
      },
      {
        "linkURL": "https://docs.sample-battery.example.com/carbon-footprint/BAT-NMC811-75-study.pdf",
        "linkName": "Carbon Footprint Study — 75 kWh Battery Pack",
        "mediaType": "application/pdf",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/carbonFootprintStudy"
      },
      {
        "linkURL": "https://docs.sample-battery.example.com/spare-parts/BAT-NMC811-75.html",
        "linkName": "Spare Parts and Service Information",
        "mediaType": "text/html",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/sparePartsInfo"
      },
      {
        "linkURL": "https://docs.sample-battery.example.com/safety/BAT-NMC811-75-measures.pdf",
        "linkName": "Safety Measures",
        "mediaType": "application/pdf",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/safetyMeasures"
      },
      {
        "linkURL": "https://docs.sample-battery.example.com/end-of-life/battery-collection-guidance.pdf",
        "linkName": "Battery Collection and End-of-Life Treatment Guidance",
        "mediaType": "application/pdf",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/endOfLifeInfo"
      },
      {
        "linkURL": "https://docs.sample-battery.example.com/conformity/eu-doc-BAT-NMC811-75.pdf",
        "linkName": "EU Declaration of Conformity",
        "mediaType": "application/pdf",
        "linkType": "https://test.uncefact.org/vocabulary/linkTypes/euDeclarationOfConformity"
      }
    ]
  },
  "relatedParty": {
    "type": "Property",
    "value": [
      {
        "role": "manufacturer",
        "party": {
          "id": "did:web:sample-battery.example.com",
          "name": "Sample Battery Mfg GmbH",
          "registeredId": "BAT-001",
          "idScheme": {
            "id": "https://sample-register.example.com",
            "name": "Sample Commercial Register"
          },
          "registrationCountry": {
            "countryCode": "DE",
            "countryName": "Germany"
          }
        }
      }
    ]
  },
  "producedAtFacility": {
    "type": "Property",
    "value": {
      "id": "https://facility-register.example.com/fac-003",
      "name": "Sample Battery Factory",
      "registeredId": "fac-003",
      "idScheme": {
        "id": "https://facility-register.example.com",
        "name": "UNTP Sample Facility Register"
      }
    }
  },
  "productionDate": {
    "type": "Property",
    "value": "2025-03-01"
  },
  "countryOfProduction": {
    "type": "Property",
    "value": {
      "countryCode": "DE",
      "countryName": "Germany"
    }
  },
  "dimensions": {
    "type": "Property",
    "value": {
      "weight": {
        "value": 450,
        "unit": "KGM"
      },
      "length": {
        "value": 2100,
        "unit": "MMT"
      },
      "width": {
        "value": 1500,
        "unit": "MMT"
      },
      "height": {
        "value": 150,
        "unit": "MMT"
      }
    }
  },
  "materialProvenance": {
    "type": "Property",
    "value": [
      {
        "name": "Copper cathode",
        "originCountry": {
          "countryCode": "JP",
          "countryName": "Japan"
        },
        "materialType": {
          "code": "41521",
          "name": "Unwrought copper",
          "definition": "Copper, unrefined; copper anodes for electrolytic refining; refined copper and copper alloys, unwrought.",
          "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
          "schemeName": "UN Central Product Classification (CPC)"
        },
        "massFraction": 0.08,
        "mass": {
          "value": 36,
          "unit": "KGM"
        },
        "recycledMassFraction": 0.12,
        "hazardous": false
      },
      {
        "name": "Cobalt sulphate",
        "originCountry": {
          "countryCode": "CD",
          "countryName": "Congo (Democratic Republic of the)"
        },
        "materialType": {
          "code": "14210",
          "name": "Cobalt ores and concentrates",
          "definition": "Cobalt ores and concentrates.",
          "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
          "schemeName": "UN Central Product Classification (CPC)"
        },
        "massFraction": 0.05,
        "mass": {
          "value": 22.5,
          "unit": "KGM"
        },
        "recycledMassFraction": 0.16,
        "hazardous": false
      },
      {
        "name": "Lithium carbonate",
        "originCountry": {
          "countryCode": "CL",
          "countryName": "Chile"
        },
        "materialType": {
          "code": "14290",
          "name": "Other non-ferrous metal ores and concentrates",
          "definition": "Lithium, beryllium, and other non-ferrous metal ores and concentrates.",
          "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
          "schemeName": "UN Central Product Classification (CPC)"
        },
        "massFraction": 0.12,
        "mass": {
          "value": 54,
          "unit": "KGM"
        },
        "recycledMassFraction": 0.06,
        "hazardous": false
      },
      {
        "name": "Nickel sulphate",
        "originCountry": {
          "countryCode": "ID",
          "countryName": "Indonesia"
        },
        "materialType": {
          "code": "14230",
          "name": "Nickel ores and concentrates",
          "definition": "Nickel ores and concentrates.",
          "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
          "schemeName": "UN Central Product Classification (CPC)"
        },
        "massFraction": 0.35,
        "mass": {
          "value": 157.5,
          "unit": "KGM"
        },
        "recycledMassFraction": 0.08,
        "hazardous": false
      },
      {
        "name": "Graphite (anode material)",
        "originCountry": {
          "countryCode": "MZ",
          "countryName": "Mozambique"
        },
        "materialType": {
          "code": "15310",
          "name": "Natural graphite",
          "definition": "Natural graphite.",
          "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
          "schemeName": "UN Central Product Classification (CPC)"
        },
        "massFraction": 0.18,
        "mass": {
          "value": 81,
          "unit": "KGM"
        },
        "recycledMassFraction": 0,
        "hazardous": false
      },
      {
        "name": "Other components (electrolyte, separator, casing, BMS)",
        "originCountry": {
          "countryCode": "DE",
          "countryName": "Germany"
        },
        "materialType": {
          "code": "46410",
          "name": "Primary cells and primary batteries",
          "definition": "Primary cells and primary batteries and parts thereof.",
          "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
          "schemeName": "UN Central Product Classification (CPC)"
        },
        "massFraction": 0.22,
        "mass": {
          "value": 99,
          "unit": "KGM"
        },
        "recycledMassFraction": 0.25,
        "hazardous": false
      }
    ]
  },
  "packaging": {
    "type": "Property",
    "value": {
      "description": "Reinforced steel transit crate with foam inserts",
      "dimensions": {
        "weight": {
          "value": 35,
          "unit": "KGM"
        },
        "length": {
          "value": 2300,
          "unit": "MMT"
        },
        "width": {
          "value": 1700,
          "unit": "MMT"
        },
        "height": {
          "value": 350,
          "unit": "MMT"
        }
      },
      "materialUsed": [
        {
          "name": "Steel crate",
          "originCountry": {
            "countryCode": "DE",
            "countryName": "Germany"
          },
          "materialType": {
            "code": "41211",
            "name": "Flat-rolled products of iron or non-alloy steel",
            "schemeId": "https://unstats.un.org/unsd/classifications/Econ/cpc/",
            "schemeName": "UN Central Product Classification (CPC)"
          },
          "massFraction": 0.85,
          "recycledMassFraction": 0.7,
          "hazardous": false
        }
      ]
    }
  },
  "productLabel": {
    "type": "Property",
    "value": [
      {
        "name": "CE Marking",
        "description": "EU conformity marking for the battery pack",
        "imageData": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
        "mediaType": "image/png"
      },
      {
        "name": "Separate Collection Symbol",
        "description": "Crossed-out wheeled bin indicating separate collection requirement per EU Battery Regulation Article 13",
        "imageData": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
        "mediaType": "image/png"
      },
      {
        "name": "Carbon Footprint Performance Class",
        "description": "Battery carbon footprint class label (Class B) per EU Battery Regulation Article 7",
        "imageData": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
        "mediaType": "image/png"
      }
    ]
  },
  "performanceClaim": {
    "type": "Property",
    "value": [
      {
        "id": "https://sample-battery.example.com/claims/battery-carbon-2025",
        "name": "Battery Carbon Footprint",
        "description": "Cradle-to-gate carbon footprint of the 75 kWh battery pack per kWh of capacity, covering all lifecycle stages as required by EU Battery Regulation Article 7.",
        "referenceRegulation": [
          {
            "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
            "name": "EU Battery Regulation (EU) 2023/1542"
          }
        ],
        "referenceCriteria": [
          {
            "id": "https://sample-scheme.responsiblebusiness.org/criteria/ghg-reporting/v8",
            "name": "GHG Emissions Reporting (RBA Code of Conduct Section C.1)"
          }
        ],
        "claimDate": "2025-03-01",
        "claimedPerformance": [
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/product-carbon-footprint",
              "name": "Product Carbon Footprint"
            },
            "measure": {
              "value": 61,
              "unit": "KGM"
            },
            "score": {
              "code": "B",
              "rank": 2,
              "definition": "Carbon footprint performance class B per EU Battery Regulation"
            }
          }
        ],
        "evidence": [
          {
            "linkURL": "https://credentials.sample-cab.example.com/dcc/carbon-verification-bat-75kwh",
            "linkName": "Carbon Footprint Verification — Sample CAB",
            "mediaType": "application/ld+json",
            "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dcc"
          }
        ],
        "conformityTopic": [
          {
            "id": "https://vocabulary.uncefact.org/conformity-topic/greenhouse-gas-emissions",
            "name": "Greenhouse Gas Emissions"
          }
        ]
      },
      {
        "id": "https://sample-battery.example.com/claims/battery-recycled-2025",
        "name": "Recycled Content — Battery Pack",
        "description": "Recycled content percentages for critical raw materials (cobalt, lithium, nickel, lead) as required by EU Battery Regulation Article 8.",
        "referenceRegulation": [
          {
            "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
            "name": "EU Battery Regulation (EU) 2023/1542"
          }
        ],
        "referenceCriteria": [
          {
            "id": "https://sample-scheme.responsiblebusiness.org/criteria/recycled-content/v8",
            "name": "Recycled Content Requirements (RBA Code of Conduct Section C.5)"
          }
        ],
        "claimDate": "2025-03-01",
        "claimedPerformance": [
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
              "name": "Recycled Content Percentage"
            },
            "measure": {
              "value": 16,
              "unit": "P1"
            }
          },
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
              "name": "Cobalt Recycled Content"
            },
            "measure": {
              "value": 16,
              "unit": "P1"
            }
          },
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
              "name": "Lithium Recycled Content"
            },
            "measure": {
              "value": 6,
              "unit": "P1"
            }
          },
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/recycled-content-percentage",
              "name": "Nickel Recycled Content"
            },
            "measure": {
              "value": 8,
              "unit": "P1"
            }
          }
        ],
        "conformityTopic": [
          {
            "id": "https://vocabulary.uncefact.org/conformity-topic/recycled-material-integration",
            "name": "Recycled Material Integration"
          }
        ]
      },
      {
        "id": "https://sample-battery.example.com/claims/battery-efficiency-2025",
        "name": "Round Trip Energy Efficiency",
        "description": "Initial round trip energy efficiency and projected efficiency at 50% of cycle-life.",
        "referenceRegulation": [
          {
            "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
            "name": "EU Battery Regulation (EU) 2023/1542"
          }
        ],
        "referenceCriteria": [
          {
            "id": "https://sample-scheme.responsiblebusiness.org/criteria/energy-efficiency/v8",
            "name": "Energy Efficiency (RBA Code of Conduct Section C.3)"
          }
        ],
        "claimDate": "2025-03-01",
        "claimedPerformance": [
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/energy-intensity",
              "name": "Initial Round Trip Energy Efficiency"
            },
            "measure": {
              "value": 95,
              "unit": "P1"
            }
          },
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/energy-intensity",
              "name": "Round Trip Energy Efficiency at 50% Cycle-life"
            },
            "measure": {
              "value": 90,
              "unit": "P1"
            }
          }
        ],
        "conformityTopic": [
          {
            "id": "https://vocabulary.uncefact.org/conformity-topic/energy-optimization",
            "name": "Energy Optimization"
          }
        ]
      },
      {
        "id": "https://sample-battery.example.com/claims/battery-due-diligence-2025",
        "name": "Ethical Material Sourcing",
        "description": "Compliance with supply chain due diligence obligations under EU Battery Regulation Articles 48-52 and OECD Due Diligence Guidance for Responsible Supply Chains of Minerals.",
        "referenceRegulation": [
          {
            "id": "https://eur-lex.europa.eu/eli/reg/2023/1542/oj",
            "name": "EU Battery Regulation (EU) 2023/1542"
          }
        ],
        "referenceStandard": [
          {
            "id": "https://www.oecd.org/corporate/mne/mining.htm",
            "name": "OECD Due Diligence Guidance for Responsible Supply Chains of Minerals"
          }
        ],
        "referenceCriteria": [
          {
            "id": "https://sample-scheme.responsiblebusiness.org/criteria/responsible-minerals/v8",
            "name": "Responsible Minerals Sourcing (RBA Code of Conduct Section C.7)"
          }
        ],
        "claimDate": "2025-03-01",
        "claimedPerformance": [
          {
            "metric": {
              "id": "https://vocabulary.uncefact.org/performance-metric/supplier-due-diligence-coverage",
              "name": "Supplier Due Diligence Coverage"
            },
            "score": {
              "code": "compliant",
              "rank": 1,
              "definition": "Fully compliant with due diligence obligations"
            }
          }
        ],
        "evidence": [
          {
            "linkURL": "https://credentials.sample-cab.example.com/dcc/due-diligence-bat-2025",
            "linkName": "Third-party Due Diligence Assurance — Sample CAB",
            "mediaType": "application/ld+json",
            "linkType": "https://test.uncefact.org/vocabulary/linkTypes/dcc"
          }
        ],
        "conformityTopic": [
          {
            "id": "https://vocabulary.uncefact.org/conformity-topic/ethical-material-sourcing",
            "name": "Ethical Material Sourcing"
          }
        ]
      }
    ]
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/untp-v0.8.0/models/Product/context.jsonld"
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
