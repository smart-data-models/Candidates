<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Dataset
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC0-1.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A CF-netCDF dataset (one netCDF file or aggregation), described by its CF global attributes (CF Metadata Conventions 1.13, Section 2.6 and Appendix A, attributes with use G/Gr). Attribute names are kept verbatim except 'source' -&gt; 'cfSource' and 'location' -&gt; 'cfLocation'.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Dataset'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `comment[string]`: Miscellaneous information about the data or methods used to produce it. (CF 1.13 Appendix A: type string; used on global attribute, coordinate variables, data variables; defined in Section 2.6.2, Description of file contents.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/comment](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/comment)
- `Conventions[string]`: Name of the conventions followed by the dataset. Section 2.6.1: files following CF 1.13 must set it to a string containing CF-1.13; several conventions may be listed, separated by blanks or commas. (CF 1.13 Appendix A: type string; used on global attribute; defined in NUG Appendix A, Attribute Conventions.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/Conventions](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/Conventions)
- `external_variables[string]`: Identifies variables which are named by cell_measures attributes in the file but which are not present in the file. (CF 1.13 Appendix A: type string; used on global attribute; defined in Section 2.6.3, External variables, Section 7.2, Cell Measures.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/external_variables](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/external_variables)
- `featureType[string]`: Specifies the type of discrete sampling geometry to which the data in the scope of this attribute belongs, and implies that all data variables in the scope of this attribute contain collections of features of that type. Section 9.4 / Table 9.1: one of point, timeSeries, trajectory, profile, timeSeriesProfile, trajectoryProfile (case-insensitive). (CF 1.13 Appendix A: type string; used on global attribute; defined in Section 9.4, The featureType attribute.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/featureType](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/featureType)
- `history[string]`: List of the applications that have modified the original data. (CF 1.13 Appendix A: type string; used on global attribute, group attribute; defined in NUG Appendix A, Attribute Conventions.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/history](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/history)
- `institution[string]`: Where the original data was produced. (CF 1.13 Appendix A: type string; used on global attribute, data variables; defined in Section 2.6.2, Description of file contents.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/institution](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/institution)
- `references[string]`: References that describe the data or methods used to produce it. (CF 1.13 Appendix A: type string; used on global attribute, data variables; defined in Section 2.6.2, Description of file contents.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/references](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/references)
- `cfSource[string]`: Method of production of the original data. (CF 1.13 Appendix A: type string; used on global attribute, data variables; defined in Section 2.6.2, Description of file contents.) CF attribute 'source', renamed because 'source' is the Smart Data Models common source property. Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/source](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/source)
- `title[string]`: Short description of the file contents. (CF 1.13 Appendix A: type string; used on global attribute, group attribute; defined in NUG Appendix A, Attribute Conventions.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/title](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/title)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `Conventions`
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
Dataset:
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
      - Dataset
      description: NGSI-LD Entity type. It must be equal to 'Dataset'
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
    comment:
      description: 'Miscellaneous information about the data or methods used to produce it. (CF 1.13 Appendix A: type string; used on global attribute, coordinate variables, data variables; defined in Section 2.6.2, Description of file contents.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/comment
      type: string
    Conventions:
      description: 'Name of the conventions followed by the dataset. Section 2.6.1: files following CF 1.13 must set it to a string containing CF-1.13; several conventions may be listed, separated by blanks or commas. (CF 1.13 Appendix A: type string; used on global attribute; defined in NUG Appendix A, Attribute Conventions.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/Conventions
      type: string
      pattern: CF-1\.[0-9]+
    external_variables:
      description: 'Identifies variables which are named by cell_measures attributes in the file but which are not present in the file. (CF 1.13 Appendix A: type string; used on global attribute; defined in Section 2.6.3, External variables, Section 7.2, Cell Measures.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/external_variables
      type: string
    featureType:
      description: 'Specifies the type of discrete sampling geometry to which the data in the scope of this attribute belongs, and implies that all data variables in the scope of this attribute contain collections of features of that type. Section 9.4 / Table 9.1: one of point, timeSeries, trajectory, profile, timeSeriesProfile, trajectoryProfile (case-insensitive). (CF 1.13 Appendix A: type string; used on global attribute; defined in Section 9.4, The featureType attribute.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/featureType
      type: string
      pattern: ^([pP][oO][iI][nN][tT]|[tT][iI][mM][eE][sS][eE][rR][iI][eE][sS]|[tT][rR][aA][jJ][eE][cC][tT][oO][rR][yY]|[pP][rR][oO][fF][iI][lL][eE]|[tT][iI][mM][eE][sS][eE][rR][iI][eE][sS][pP][rR][oO][fF][iI][lL][eE]|[tT][rR][aA][jJ][eE][cC][tT][oO][rR][yY][pP][rR][oO][fF][iI][lL][eE])$
    history:
      description: 'List of the applications that have modified the original data. (CF 1.13 Appendix A: type string; used on global attribute, group attribute; defined in NUG Appendix A, Attribute Conventions.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/history
      type: string
    institution:
      description: 'Where the original data was produced. (CF 1.13 Appendix A: type string; used on global attribute, data variables; defined in Section 2.6.2, Description of file contents.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/institution
      type: string
    references:
      description: 'References that describe the data or methods used to produce it. (CF 1.13 Appendix A: type string; used on global attribute, data variables; defined in Section 2.6.2, Description of file contents.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/references
      type: string
    cfSource:
      description: 'Method of production of the original data. (CF 1.13 Appendix A: type string; used on global attribute, data variables; defined in Section 2.6.2, Description of file contents.) CF attribute ''source'', renamed because ''source'' is the Smart Data Models common source property.'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/source
      type: string
    title:
      description: 'Short description of the file contents. (CF 1.13 Appendix A: type string; used on global attribute, group attribute; defined in NUG Appendix A, Attribute Conventions.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#attribute-appendix/title
      type: string
  type: object
  description: A CF-netCDF dataset (one netCDF file or aggregation), described by its CF global attributes (CF Metadata Conventions 1.13, Section 2.6 and Appendix A, attributes with use G/Gr). Attribute names are kept verbatim except 'source' -> 'cfSource' and 'location' -> 'cfLocation'.
  required:
  - id
  - type
  - Conventions
  x-version: 0.0.1
  x-model-tags: CF,CFConventions,netCDF,Climate,Forecast,Earth observation,Environment
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cf-conventions/models/Dataset/schema.json
  x-license-url: https://spdx.org/licenses/CC0-1.0.html
  x-disclaimer: Redistribution and use in source and binary forms, with or without modification, are permitted provided that the license conditions are met. Copyleft (c) 2023 Contributors to Smart Data Models Program
  x-derived-from: ''
```

</details>
<!-- /60-ModelYaml -->

<!-- 70-MiddleNotes -->
<!-- /70-MiddleNotes -->

<!-- 80-Examples -->
## Example payloads

#### Dataset NGSI-v2 key-values Example

Here is an example of a Dataset in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Dataset:psl.noaa.gov:NARR:Dailies:monolevel:air.2m.2024",
  "type": "Dataset",
  "Conventions": "CF-1.2",
  "institution": "National Centers for Environmental Prediction",
  "title": "Daily NARR",
  "history": "created Sat Mar 26 04:54:47 MDT 2016 by NOAA/ESRL/PSD",
  "references": "https://www.esrl.noaa.gov/psd/data/gridded/data.narr.html",
  "cfSource": "http://www.emc.ncep.noaa.gov/mmb/rreanl/index.html",
  "source": "NOAA PSL THREDDS/OPeNDAP header of NCEP North American Regional Reanalysis (NARR) daily mean 2 m air temperature, https://psl.noaa.gov/thredds/dodsC/Datasets/NARR/Dailies/monolevel/air.2m.2024.nc.das, NOAA/NCEP data (US Government work, no use restrictions; PSL asks for the acknowledgement 'NARR data provided by the NOAA PSL, Boulder, Colorado, USA, from their website at https://psl.noaa.gov'). Only CF attributes are kept; the file's non-CF attributes are left out."
}
```

</details>

#### Dataset NGSI-v2 normalized Example

Here is an example of a Dataset in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Dataset:psl.noaa.gov:NARR:Dailies:monolevel:air.2m.2024",
  "type": "Dataset",
  "Conventions": {
    "type": "Text",
    "value": "CF-1.2"
  },
  "institution": {
    "type": "Text",
    "value": "National Centers for Environmental Prediction"
  },
  "title": {
    "type": "Text",
    "value": "Daily NARR"
  },
  "history": {
    "type": "Text",
    "value": "created Sat Mar 26 04:54:47 MDT 2016 by NOAA/ESRL/PSD"
  },
  "references": {
    "type": "Text",
    "value": "https://www.esrl.noaa.gov/psd/data/gridded/data.narr.html"
  },
  "cfSource": {
    "type": "Text",
    "value": "http://www.emc.ncep.noaa.gov/mmb/rreanl/index.html"
  },
  "source": {
    "type": "Text",
    "value": "NOAA PSL THREDDS/OPeNDAP header of NCEP North American Regional Reanalysis (NARR) daily mean 2 m air temperature, https://psl.noaa.gov/thredds/dodsC/Datasets/NARR/Dailies/monolevel/air.2m.2024.nc.das, NOAA/NCEP data (US Government work, no use restrictions; PSL asks for the acknowledgement 'NARR data provided by the NOAA PSL, Boulder, Colorado, USA, from their website at https://psl.noaa.gov'). Only CF attributes are kept; the file's non-CF attributes are left out."
  }
}
```

</details>

#### Dataset NGSI-LD key-values Example

Here is an example of a Dataset in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Dataset:psl.noaa.gov:NARR:Dailies:monolevel:air.2m.2024",
  "type": "Dataset",
  "Conventions": "CF-1.2",
  "institution": "National Centers for Environmental Prediction",
  "title": "Daily NARR",
  "history": "created Sat Mar 26 04:54:47 MDT 2016 by NOAA/ESRL/PSD",
  "references": "https://www.esrl.noaa.gov/psd/data/gridded/data.narr.html",
  "cfSource": "http://www.emc.ncep.noaa.gov/mmb/rreanl/index.html",
  "source": "NOAA PSL THREDDS/OPeNDAP header of NCEP North American Regional Reanalysis (NARR) daily mean 2 m air temperature, https://psl.noaa.gov/thredds/dodsC/Datasets/NARR/Dailies/monolevel/air.2m.2024.nc.das, NOAA/NCEP data (US Government work, no use restrictions; PSL asks for the acknowledgement 'NARR data provided by the NOAA PSL, Boulder, Colorado, USA, from their website at https://psl.noaa.gov'). Only CF attributes are kept; the file's non-CF attributes are left out.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cf-conventions/models/Dataset/context.jsonld"
  ]
}
```

</details>

#### Dataset NGSI-LD normalized Example

Here is an example of a Dataset in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Dataset:psl.noaa.gov:NARR:Dailies:monolevel:air.2m.2024",
  "type": "Dataset",
  "Conventions": {
    "type": "Property",
    "value": "CF-1.2"
  },
  "institution": {
    "type": "Property",
    "value": "National Centers for Environmental Prediction"
  },
  "title": {
    "type": "Property",
    "value": "Daily NARR"
  },
  "history": {
    "type": "Property",
    "value": "created Sat Mar 26 04:54:47 MDT 2016 by NOAA/ESRL/PSD"
  },
  "references": {
    "type": "Property",
    "value": "https://www.esrl.noaa.gov/psd/data/gridded/data.narr.html"
  },
  "cfSource": {
    "type": "Property",
    "value": "http://www.emc.ncep.noaa.gov/mmb/rreanl/index.html"
  },
  "source": {
    "type": "Property",
    "value": "NOAA PSL THREDDS/OPeNDAP header of NCEP North American Regional Reanalysis (NARR) daily mean 2 m air temperature, https://psl.noaa.gov/thredds/dodsC/Datasets/NARR/Dailies/monolevel/air.2m.2024.nc.das, NOAA/NCEP data (US Government work, no use restrictions; PSL asks for the acknowledgement 'NARR data provided by the NOAA PSL, Boulder, Colorado, USA, from their website at https://psl.noaa.gov'). Only CF attributes are kept; the file's non-CF attributes are left out."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cf-conventions/models/Dataset/context.jsonld"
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
