<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: WellLog
===============
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A well log is a data type that correlates a particular measurement or multiple measurements in a wellbore against depth and/or time within that wellbore. When plotted visually, well logs are typically long line graphs (called curves) but may sometimes be discrete points or intervals. This schema object is intended for digital well logs, not raster log files or raster calibration files, but may be used for the latter in the absence of a defined OSDU schema for these use cases. (OSDU kind osdu:wks:work-product-component--WellLog:1.5.0, OSDU Data Definitions v0.30.1. The attributes of the record's `data` block are entity attributes, with their OSDU names verbatim; the record envelope keeps osduId (OSDU `id`), kind, tags, ancestry, meta and legal; acl, version and the system audit fields are left out. OSDU abstract schemas used by nested attributes are in $defs.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:WellLog:&lt;namespace&gt;:&lt;code&gt;, built from the OSDU record id &lt;namespace&gt;:work-product-component--WellLog:&lt;code&gt; (kept in osduId).
- `type[string]`: NGSI-LD Entity type. It must be equal to 'WellLog'
- `dateCreated[date-time]`: Entity creation timestamp. It may correspond to the OSDU system property createTime. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. It may correspond to the OSDU system property modifyTime. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data (not to be confused with the OSDU attribute `Source`).
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `osduId[string]`: OSDU record id (renamed from `id`, an NGSI-LD reserved term). Previously called ResourceID or SRN which identifies this OSDU resource object without version. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/id](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/id)
- `kind[string]`: The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/. For this model: osdu:wks:work-product-component--WellLog:1.5.0 (or another version of the same kind). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/kind](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/kind)
- `tags[object]`: A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/tags](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/tags)
- `ancestry[object]`: The links to data, which constitute the inputs, from which this record instance is derived. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/ancestry](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/ancestry)
  - `parents[array]`: An array of none, one or many entity references of 'direct parents' in the data platform, which mark the current record as a derivative. In contrast to other relationships, the source record version is required. During record creation or update the ancestry.parents[] relationships are used to collect the legal tags from the sources and aggregate them in the legal.legaltags[] array. As a consequence, should e.g., one or more of the legal tags of the source data expire, the access to the derivatives is also terminated. For details, see ComplianceService tutorial, 'Creating derivative Records'.
- `meta[array]`: The Frame of Reference meta data section linking the named properties to self-contained definitions. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/meta](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/meta)
- `legal[object]`: The entity's legal tags and compliance status. The actual contents associated with the legal tags is managed by the Compliance Service. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/legal](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/legal)
  - `legaltags[array]`: The list of legal tags, which resolve to legal properties (like country of origin, export classification code, etc.) and rules with the help of the Compliance Service.
  - `otherRelevantDataCountries[array]`: The list of other relevant data countries as an array of two-letter country codes, see https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2.
  - `status[string]`: The legal status. Set by the system after evaluation against the compliance rules associated with the legaltags using the Compliance Service.
- `ResourceHomeRegionID[string]`: The name of the home [cloud environment] region for this OSDU resource object. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceHomeRegionID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceHomeRegionID)
- `ResourceHostRegionIDs[array]`: The name of the host [cloud environment] region(s) for this OSDU resource object. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceHostRegionIDs](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceHostRegionIDs)
- `ResourceCurationStatus[string]`: Describes the current Curation status. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceCurationStatus](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceCurationStatus)
- `ResourceLifecycleStatus[string]`: Describes the current Resource Lifecycle status. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceLifecycleStatus](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceLifecycleStatus)
- `ResourceSecurityClassification[string]`: Classifies the security level of the resource. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceSecurityClassification](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceSecurityClassification)
- `Source[string]`: The entity that produced the record, or from which it is received; could be an organization, agency, system, internal team, or individual. For informational purposes only, the list of sources is not governed. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/Source](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/Source)
- `ExistenceKind[string]`: Where does this data resource sit in the cradle-to-grave span of its existence?. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ExistenceKind](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ExistenceKind)
- `Datasets[array]`: The record id, which identifies this OSDU File or dataset resource. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/Datasets](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/Datasets)
- `DDMSDatasets[array]`: An array of references to content in Domain Data Management Services represented by this work-product-component. The references are formed as URI following https://www.rfc-editor.org/rfc/rfc3986#page-16. This property is exclusively populated by DDMSs. If a work-product-component is represented in more than one DDMS, DDMSs are obliged to find the specific reference by inspecting the URI's authority values matching the DDMS id. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/DDMSDatasets](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/DDMSDatasets)
- `Artefacts[array]`: An array of Artefacts - each artefact has a Role, Resource tuple. An artefact is distinct from the file, in the sense certain valuable information is generated during loading process (Artefact generation process). Examples include retrieving location data, performing an OCR which may result in the generation of artefacts which need to be preserved distinctly. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/Artefacts](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/Artefacts)
- `IsExtendedLoad[boolean]`: A flag that indicates if the work product component is undergoing an extended load. It reflects the fact that the work product component is in an early stage and may be updated before finalization. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/IsExtendedLoad](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/IsExtendedLoad)
- `IsDiscoverable[boolean]`: A flag that indicates if the work product component is searchable, which means covered in the search index. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/IsDiscoverable](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/IsDiscoverable)
- `TechnicalAssurances[array]`: Describes a record's overall suitability for general business consumption based on data quality. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single preferred or definitive record by comparison with other records. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/TechnicalAssurances](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/TechnicalAssurances)
- `NameAliases[array]`: Alternative names, including historical, by which this work-product-component is/has been known (it should include all the identifiers). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/NameAliases](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/NameAliases)
- `Name[string]`: Name. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/Name](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/Name)
- `Description[string]`: Description. Summary of the work product component. Not the same as Remark which captures thoughts of creator about the wpc. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/Description](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/Description)
- `CreationDateTime[date-time]`: Date that a resource (work product component here) is formed outside of OSDU before loading (e.g. publication date). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/CreationDateTime](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/CreationDateTime)
- `Tags[array]`: Array of key words to identify the work product, especially to help in search. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/Tags](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/Tags)
- `SpatialPoint[object]`: A centroid point that reflects the locale of the content of the work product component (location of the subject matter). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/SpatialPoint](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/SpatialPoint)
  - `SpatialLocationCoordinatesDate[date-time]`: Date when coordinates were measured or retrieved.
  - `QuantitativeAccuracyBandID[string]`: An approximate quantitative assessment of the quality of a location (accurate to &gt; 500 m (i.e. not very accurate)), to &lt; 1 m, etc.
  - `QualitativeSpatialAccuracyTypeID[string]`: A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.
  - `CoordinateQualityCheckPerformedBy[string]`: The user who performed the Quality Check.
  - `CoordinateQualityCheckDateTime[date-time]`: The date of the Quality Check.
  - `CoordinateQualityCheckRemarks[array]`: Freetext remarks on Quality Check.
  - `AsIngestedCoordinates[object]`: The original or 'as ingested' coordinates (Point, MultiPoint, LineString, MultiLineString, Polygon or MultiPolygon). The name 'AsIngestedCoordinates' was chosen to contrast it to 'OriginalCoordinates', which carries the uncertainty whether any coordinate operations took place before ingestion. In cases where the original CRS is different from the as-ingested CRS, the AppliedOperations can also contain the list of operations applied to the coordinate prior to ingestion. The data structure is similar to GeoJSON FeatureCollection, however in a CRS context explicitly defined within the AbstractAnyCrsFeatureCollection. The coordinate sequence follows GeoJSON standard, i.e. 'eastward/longitude', 'northward/latitude' {, 'upward/height' unless overridden by an explicit direction in the AsIngestedCoordinates.VerticalCoordinateReferenceSystemID}.
  - `Wgs84Coordinates[object]`: The normalized coordinates (Point, MultiPoint, LineString, MultiLineString, Polygon or MultiPolygon) based on WGS 84 (EPSG:4326 for 2-dimensional coordinates, EPSG:4326 + EPSG:5714 (MSL) for 3-dimensional coordinates). This derived coordinate representation is intended for global discoverability only. The schema of this substructure is identical to the GeoJSON FeatureCollection https://geojson.org/schema/FeatureCollection.json. The coordinate sequence follows GeoJSON standard, i.e. longitude, latitude {, height}
  - `AppliedOperations[array]`: The audit trail of operations applied to the coordinates from the original state to the current state. The list may contain operations applied prior to ingestion as well as the operations applied to produce the Wgs84Coordinates. The text elements refer to ESRI style CRS and Transformation names, which may have to be translated to EPSG standard names.
  - `SpatialParameterTypeID[string]`: A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).
  - `SpatialGeometryTypeID[string]`: Indicates the expected look of the SpatialParameterType, e.g. Point, MultiPoint, LineString, MultiLineString, Polygon, MultiPolygon. The value constrains the type of geometries in the GeoJSON Wgs84Coordinates and AsIngestedCoordinates.
- `SpatialArea[object]`: A polygon boundary that reflects the locale of the content of the work product component (location of the subject matter). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/SpatialArea](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/SpatialArea)
  - `SpatialLocationCoordinatesDate[date-time]`: Date when coordinates were measured or retrieved.
  - `QuantitativeAccuracyBandID[string]`: An approximate quantitative assessment of the quality of a location (accurate to &gt; 500 m (i.e. not very accurate)), to &lt; 1 m, etc.
  - `QualitativeSpatialAccuracyTypeID[string]`: A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.
  - `CoordinateQualityCheckPerformedBy[string]`: The user who performed the Quality Check.
  - `CoordinateQualityCheckDateTime[date-time]`: The date of the Quality Check.
  - `CoordinateQualityCheckRemarks[array]`: Freetext remarks on Quality Check.
  - `AsIngestedCoordinates[object]`: The original or 'as ingested' coordinates (Point, MultiPoint, LineString, MultiLineString, Polygon or MultiPolygon). The name 'AsIngestedCoordinates' was chosen to contrast it to 'OriginalCoordinates', which carries the uncertainty whether any coordinate operations took place before ingestion. In cases where the original CRS is different from the as-ingested CRS, the AppliedOperations can also contain the list of operations applied to the coordinate prior to ingestion. The data structure is similar to GeoJSON FeatureCollection, however in a CRS context explicitly defined within the AbstractAnyCrsFeatureCollection. The coordinate sequence follows GeoJSON standard, i.e. 'eastward/longitude', 'northward/latitude' {, 'upward/height' unless overridden by an explicit direction in the AsIngestedCoordinates.VerticalCoordinateReferenceSystemID}.
  - `Wgs84Coordinates[object]`: The normalized coordinates (Point, MultiPoint, LineString, MultiLineString, Polygon or MultiPolygon) based on WGS 84 (EPSG:4326 for 2-dimensional coordinates, EPSG:4326 + EPSG:5714 (MSL) for 3-dimensional coordinates). This derived coordinate representation is intended for global discoverability only. The schema of this substructure is identical to the GeoJSON FeatureCollection https://geojson.org/schema/FeatureCollection.json. The coordinate sequence follows GeoJSON standard, i.e. longitude, latitude {, height}
  - `AppliedOperations[array]`: The audit trail of operations applied to the coordinates from the original state to the current state. The list may contain operations applied prior to ingestion as well as the operations applied to produce the Wgs84Coordinates. The text elements refer to ESRI style CRS and Transformation names, which may have to be translated to EPSG standard names.
  - `SpatialParameterTypeID[string]`: A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).
  - `SpatialGeometryTypeID[string]`: Indicates the expected look of the SpatialParameterType, e.g. Point, MultiPoint, LineString, MultiLineString, Polygon, MultiPolygon. The value constrains the type of geometries in the GeoJSON Wgs84Coordinates and AsIngestedCoordinates.
- `GeoContexts[array]`: List of geographic entities which provide context to the WPC. This may include multiple types or multiple values of the same type. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/GeoContexts](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/GeoContexts)
- `SubmitterName[string]`: Name of the person that first submitted the work product component to OSDU. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/SubmitterName](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/SubmitterName)
- `BusinessActivities[array]`: Array of business processes/workflows that the work product component has been through (ex. well planning, exploration). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/BusinessActivities](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/BusinessActivities)
- `AuthorIDs[array]`: Array of Authors' names of the work product component. Could be a person or company entity. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/AuthorIDs](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/AuthorIDs)
- `LineageAssertions[array]`: Defines relationships with other objects (any kind of Resource) upon which this work product component depends. The assertion is directed only from the asserting WPC to ancestor objects, not children. It should not be used to refer to files or artefacts within the WPC -- the association within the WPC is sufficient and Artefacts are actually children of the main WPC file. They should be recorded in the data.Artefacts[] array. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/LineageAssertions](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/LineageAssertions)
- `WellboreID[uri]`: The Wellbore where the Well Log Work Product Component was recorded In OSDU this is a record id matching ^[\w\-\.]+:master-data\-\-Wellbore:[\w\-\.\:\%]+:[0-9]*$; here it is the NGSI-LD id of the Wellbore entity (urn:ngsi-ld:Wellbore:&lt;namespace&gt;:&lt;code&gt;). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/WellboreID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/WellboreID)
- `WellLogClassID[string]`: Identifies the WellLogClass or business domain of this Well Log and associated set of curves. Examples include, Petrophysical Logs, Drilling Logs and Production Logs. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/WellLogClassID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/WellLogClassID)
- `WellLogTypeID[string]`: Well Log Type short Description such as Raw; Evaluated; Composite;. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/WellLogTypeID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/WellLogTypeID)
- `NullValue[string]`: The value used within curves to indicate there is no data over specific depth ranges. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/NullValue](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/NullValue)
- `LogServiceDateInterval[object]`: An interval built from two nested values : StartDate and EndDate. It applies to the whole log services and may apply to composite logs as [start of the first run job] and [end of the last run job]Log Service Date. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/LogServiceDateInterval](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/LogServiceDateInterval)
  - `StartDate[date-time]`: Date of entering the wellbore with logging tools before the first logging run.
  - `EndDate[date-time]`: Date of removing tool from wellbore after the final logging run.
- `ActivityType[string]`: General method or circumstance of logging - MWD, completion, etc. This is free text string. Use the Use Well Log Acquisition schema `LogRuns[].ConveyanceMethodID` property where possible to capture the conveyance method. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/ActivityType](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/ActivityType)
- `VerticalMeasurement[object]`: The vertical measurement reference for the log curves, which defines the vertical reference datum for the logged depths. Either VerticalMeasurement or VerticalMeasurementID are populated. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/VerticalMeasurement](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/VerticalMeasurement)
  - `EffectiveDateTime[date-time]`: The date and time at which a vertical measurement instance becomes effective.
  - `VerticalMeasurement[number]`: The value of the elevation or depth. Depth is positive downwards from a vertical reference or geodetic datum along a path, which can be vertical; elevation is positive upwards from a geodetic datum along a vertical path. Either can be negative.
  - `TerminationDateTime[date-time]`: The date and time at which a vertical measurement instance is no longer in effect.
  - `VerticalMeasurementTypeID[string]`: Specifies the type of vertical measurement (TD, Plugback, Kickoff, Drill Floor, Rotary Table...).
  - `VerticalMeasurementPathID[string]`: Specifies Measured Depth, True Vertical Depth, or Elevation.
  - `VerticalMeasurementSourceID[string]`: Specifies Driller vs Logger.
  - `WellboreTVDTrajectoryID[string]`: Specifies what directional survey or wellpath was used to calculate the TVD.
  - `VerticalMeasurementUnitOfMeasureID[string]`: The unit of measure for the vertical measurement. If a unit of measure and a vertical CRS are provided, the unit of measure provided is taken over the unit of measure from the CRS.
  - `VerticalCRSID[string]`: A vertical coordinate reference system defines the origin for height or depth values. It is expected that either VerticalCRSID or VerticalReferenceID reference is provided in a given vertical measurement array object, but not both.
  - `VerticalReferenceID[string]`: The reference point from which the relative vertical measurement is made. This is only populated if the measurement has no VerticalCRSID specified. The value entered must match the VerticalMeasurementID for another vertical measurement array element in Wellbore or Well or in a related parent facility. The relationship should be declared explicitly in VerticalReferenceEntityID. Any chain of measurements must ultimately resolve to a Vertical CRS. It is expected that a VerticalCRSID or a VerticalReferenceID is provided in a given vertical measurement array object, but not both.
  - `VerticalReferenceEntityID[string]`: This relationship identifies the entity (aka record) in which the VerticalReferenceID is found; It could be a different OSDU entity or a self-reference. For example, a Wellbore VerticalMeasurement may reference a member of a VerticalMeasurements[] array in its parent Well record. Alternatively, VerticalReferenceEntityID may be populated with the ID of its own Wellbore record to make explicit that VerticalReferenceID is intended to be found in this record, not another.
  - `VerticalMeasurementDescription[string]`: Text which describes a vertical measurement in detail.
- `Curves[array]`: . Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/Curves.](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/Curves.)
- `FrameIdentifier[string]`: Required for complex DLIS format files defined by having multiple Logical Files and/or multiple Frames. The Frame Identifier is a numerical attribute that represents the interval spacing of the data within the frame. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/FrameIdentifier](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/FrameIdentifier)
- `LogicalFileIdentifier[string]`: Required for complex DLIS format files defined by having multiple Logical Files and/or multiple Frames. The Logical File Identifier is a numerical attribute that represents the collection of a series of data groups (e.g. logging passes within a single logging run), and each Logical File may contain one or multiple Frames. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/LogicalFileIdentifier](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/LogicalFileIdentifier)
- `SamplingInterval[number]`: For regularly sampled curves this property holds the sampling interval. For non regular sampled data this property is not set. This property can be captured here for composite log sets and within the Well Log Acquisition schema for raw data for each Log Run using the `LogRun[].SamplingInterval`. The IsRegular flag indicates whether SamplingInterval is required. Unit of measure given by the record's meta[] frame of reference (UOM). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SamplingInterval](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SamplingInterval)
- `ReferenceCurveID[string]`: The name of the curve that holds the primary index (reference) values. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/ReferenceCurveID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/ReferenceCurveID)
- `SamplingStart[number]`: The start value/first value of the ReferenceCurveID, typically the smallest value that represents the depth or time of the logging. At Well Log level, this is designed to represent the smallest sampling interval of any and all individual logging runs and passes. Unit of measure given by the record's meta[] frame of reference (UOM). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SamplingStart](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SamplingStart)
- `SamplingStop[number]`: The stop value/last value of the ReferenceCurveID, typically the largest value that represents depth or time of the logging. At the Well Log level, this is designed to represent the largest sampling interval of any and all individual logging runs and passes. Unit of measure given by the record's meta[] frame of reference (UOM). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SamplingStop](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SamplingStop)
- `SamplingDomainTypeID[string]`: The along wellbore reference value for the Well Log data (e.g. Measured Depth, True Vertical Depth, One-way Travel Time, Calendar Time). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SamplingDomainTypeID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SamplingDomainTypeID)
- `CandidateReferenceCurveIDs[array]`: These are candidate reference curves, not real indices, which can be used to create look-up/transformation tables. These candidate reference curves are generally not populated, except in the cases where multiple reference curves are present, e.g. measured depth and time. Supported use cases can be found in WorkedExamples. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/CandidateReferenceCurveIDs](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/CandidateReferenceCurveIDs)
- `ZeroTime[date-time]`: Optional time reference for (calendar) time logs. The ISO date time string representing zero time. Not to be confused with seismic travel time zero. The latter is defined by SeismicReferenceDatum. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/ZeroTime](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/ZeroTime)
- `SeismicReferenceElevation[object]`: Populated only if the WellLog represents time-depth relationships or check shots. It is expressed via the standard AbstractFacilityVerticalMeasurement. The following properties are expected to be present: VerticalMeasurementPathID (typically elevation), VerticalMeasurementTypeID as SeismicReferenceDatum, VerticalMeasurement holding the offset to either the VerticalCRSID or the chained VerticalReferenceID in the parent Wellbore. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SeismicReferenceElevation](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SeismicReferenceElevation)
  - `EffectiveDateTime[date-time]`: The date and time at which a vertical measurement instance becomes effective.
  - `VerticalMeasurement[number]`: The value of the elevation or depth. Depth is positive downwards from a vertical reference or geodetic datum along a path, which can be vertical; elevation is positive upwards from a geodetic datum along a vertical path. Either can be negative.
  - `TerminationDateTime[date-time]`: The date and time at which a vertical measurement instance is no longer in effect.
  - `VerticalMeasurementTypeID[string]`: Specifies the type of vertical measurement (TD, Plugback, Kickoff, Drill Floor, Rotary Table...).
  - `VerticalMeasurementPathID[string]`: Specifies Measured Depth, True Vertical Depth, or Elevation.
  - `VerticalMeasurementSourceID[string]`: Specifies Driller vs Logger.
  - `WellboreTVDTrajectoryID[string]`: Specifies what directional survey or wellpath was used to calculate the TVD.
  - `VerticalMeasurementUnitOfMeasureID[string]`: The unit of measure for the vertical measurement. If a unit of measure and a vertical CRS are provided, the unit of measure provided is taken over the unit of measure from the CRS.
  - `VerticalCRSID[string]`: A vertical coordinate reference system defines the origin for height or depth values. It is expected that either VerticalCRSID or VerticalReferenceID reference is provided in a given vertical measurement array object, but not both.
  - `VerticalReferenceID[string]`: The reference point from which the relative vertical measurement is made. This is only populated if the measurement has no VerticalCRSID specified. The value entered must match the VerticalMeasurementID for another vertical measurement array element in Wellbore or Well or in a related parent facility. The relationship should be declared explicitly in VerticalReferenceEntityID. Any chain of measurements must ultimately resolve to a Vertical CRS. It is expected that a VerticalCRSID or a VerticalReferenceID is provided in a given vertical measurement array object, but not both.
  - `VerticalReferenceEntityID[string]`: This relationship identifies the entity (aka record) in which the VerticalReferenceID is found; It could be a different OSDU entity or a self-reference. For example, a Wellbore VerticalMeasurement may reference a member of a VerticalMeasurements[] array in its parent Well record. Alternatively, VerticalReferenceEntityID may be populated with the ID of its own Wellbore record to make explicit that VerticalReferenceID is intended to be found in this record, not another.
  - `VerticalMeasurementDescription[string]`: Text which describes a vertical measurement in detail.
- `IsRegular[boolean]`: Boolean property indicating the sampling mode of the ReferenceCurveID. True means all reference curve values are regularly spaced (see SamplingInterval); false means irregular or discrete sample spacing. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/IsRegular](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/IsRegular)
- `WellLogAcquisitionDetails[object]`: The Well Log Acquisition details object captures Information relevant to the well log acquisition, such as the specific acquisition job, log runs and log passes that this well log information derives from. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/WellLogAcquisitionDetails](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/WellLogAcquisitionDetails)
  - `WellLogAcquisitionID[string]`: A relationship to the Well Log Acquisition record relevant to this well log and set of log curves.
  - `LogRunIDs[array]`: A relationship to particular LogRunIDs specified within the Well Log Acquisition. There can be one or many LogRuns. Human readable reference only e.g. no reference value or pattern is available. Data quality rules can be established to assist in managing this relationship.
  - `LogPassIDs[array]`: A relationship to particular LogPassIDs specified within the Well Log Acquisition. There can be one or many LogPasses. Human readable reference only e.g. no reference value or pattern is available. Data quality rules can be established to assist in managing this relationship.
- `Remarks[array]`: A remark array for contextual information during the actual log object acquisition. Explains how the measurement in the wellbore is taken on a point in time or depth. Additional information may be included such as bad weather, tool failure, etc. Usually a part of the log header, log remark contains info specific for an acquisition run, specific for a given logging tool (multiple measurements) and/or a specific interval. In essence, log remark represents the external factors and operational environment, directly or indirectly affecting the measurement quality/uncertainty (dynamically over time/depth) - adding both noise and bias to the measurements. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/Remarks](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/Remarks)
- `ExtensionProperties[object]`: . Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/4/properties/ExtensionProperties.](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/4/properties/ExtensionProperties.)
- `location[object]`: Geojson reference to the item. Not an OSDU attribute (Smart Data Models addition): the GeoJSON geometry of the first feature of the OSDU WGS 84 coordinates (SpatialPoint (or SpatialArea).Wgs84Coordinates), copied so that NGSI-LD geo-queries work. The OSDU structure is kept unchanged in SpatialPoint (or SpatialArea).
  - `type[string]`
  - `coordinates[array]`
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `id`
- `kind`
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
WellLog:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:WellLog:<namespace>:<code>, built from the OSDU record id <namespace>:work-product-component--WellLog:<code> (kept in osduId).'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - WellLog
      description: NGSI-LD Entity type. It must be equal to 'WellLog'
      x-ngsi:
        type: Property
    dateCreated:
      type: string
      format: date-time
      description: Entity creation timestamp. It may correspond to the OSDU system property createTime.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    dateModified:
      type: string
      format: date-time
      description: Timestamp of the last modification. It may correspond to the OSDU system property modifyTime.
      x-ngsi:
        type: Property
        model: https://schema.org/DateTime
    source:
      type: string
      description: A sequence of characters giving the original source of the entity data (not to be confused with the OSDU attribute `Source`).
      x-ngsi:
        type: Property
    dataProvider:
      type: string
      description: A sequence of characters identifying the provider of the harmonised data entity.
      x-ngsi:
        type: Property
    osduId:
      description: OSDU record id (renamed from `id`, an NGSI-LD reserved term). Previously called ResourceID or SRN which identifies this OSDU resource object without version.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/id
      title: Entity ID
      type: string
      pattern: ^[\w\-\.]+:work-product-component\-\-WellLog:[\w\-\.\:\%]+$
      examples:
      - namespace:work-product-component--WellLog:c2c79f1c-90ca-5c92-b8df-04dbe438f414
    kind:
      description: 'The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/. For this model: osdu:wks:work-product-component--WellLog:1.5.0 (or another version of the same kind).'
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/kind
      title: Entity Kind
      type: string
      pattern: ^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$
      examples:
      - osdu:wks:work-product-component--WellLog:1.5.0
    tags:
      title: Tag Dictionary
      description: A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/tags
      type: object
      additionalProperties:
        type: string
      examples:
      - NameOfKey: String value
    ancestry:
      title: Ancestry
      description: The links to data, which constitute the inputs, from which this record instance is derived.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/ancestry
      type: object
      properties:
        parents:
          description: An array of none, one or many entity references of 'direct parents' in the data platform, which mark the current record as a derivative. In contrast to other relationships, the source record version is required. During record creation or update the ancestry.parents[] relationships are used to collect the legal tags from the sources and aggregate them in the legal.legaltags[] array. As a consequence, should e.g., one or more of the legal tags of the source data expire, the access to the derivatives is also terminated. For details, see ComplianceService tutorial, 'Creating derivative Records'.
          items:
            type: string
            pattern: ^[\w\-\.]+:[\w\-\.]+:[\w\-\.\:\%]+:[0-9]+$
          examples:
          - []
          title: Parents
          type: array
      additionalProperties: false
    meta:
      description: The Frame of Reference meta data section linking the named properties to self-contained definitions.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/meta
      title: Frame of Reference Meta Data
      type: array
      items:
        title: Frame of Reference Meta Data Item
        description: A meta data item, which allows the association of named properties or property values to a Unit/Measurement/CRS/Azimuth/Time context.
        oneOf:
        - kind:
            title: UOM Reference Kind
            type: string
            description: The kind of reference, 'Unit' for FrameOfReferenceUOM.
            const: Unit
          name:
            title: UOM Unit Symbol
            description: The unit symbol or name of the unit.
            type: string
            examples:
            - ft[US]
          persistableReference:
            title: UOM Persistable Reference
            description: The self-contained, persistable reference string uniquely identifying the Unit.
            type: string
            examples:
            - '{"abcd":{"a":0.0,"b":1200.0,"c":3937.0,"d":0.0},"symbol":"ft[US]","baseMeasurement":{"ancestry":"L","type":"UM"},"type":"UAD"}'
          unitOfMeasureID:
            description: SRN to unit of measure reference.
            type: string
            pattern: ^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$
            examples:
            - 'namespace:reference-data--UnitOfMeasure:ftUS:'
          propertyNames:
            title: UOM Property Names
            description: The list of property names, to which this meta data item provides Unit context to. A full path like StructureA.PropertyB is required to define a unique context; data is omitted since frame-of reference normalization only applies to the data block.
            type: array
            examples:
            - - HorizontalDeflection.EastWest
              - HorizontalDeflection.NorthSouth
            items:
              type: string
        - kind:
            title: CRS Reference Kind
            type: string
            description: The kind of reference, constant 'CRS' for FrameOfReferenceCRS.
            const: CRS
          name:
            title: CRS Name
            description: The name of the CRS.
            type: string
            examples:
            - WGS 84 / UTM zone 15N
          persistableReference:
            title: CRS Persistable Reference
            description: The self-contained, persistable reference string uniquely identifying the CRS.
            type: string
            examples:
            - '{"authCode":{"auth":"EPSG","code":"32615"},"name":"WGS_1984_UTM_Zone_15N","type":"LBC","ver":"PE_10_9_1","wkt":"PROJCS[\"WGS_1984_UTM_Zone_15N\",GEOGCS[\"GCS_WGS_1984\",DATUM[\"D_WGS_1984\",SPHEROID[\"WGS_1984\",6378137.0,298.257223563]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Transverse_Mercator\"],PARAMETER[\"False_Easting\",500000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",-93.0],PARAMETER[\"Scale_Factor\",0.9996],PARAMETER[\"Latitude_Of_Origin\",0.0],UNIT[\"Meter\",1.0],AUTHORITY[\"EPSG\",32615]]"}'
          coordinateReferenceSystemID:
            description: SRN to CRS reference.
            type: string
            pattern: ^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$
            examples:
            - 'namespace:reference-data--CoordinateReferenceSystem:Projected:EPSG::32615:'
          propertyNames:
            title: CRS Property Names
            description: The list of property names, to which this meta data item provides CRS context to. A full path like StructureA.PropertyB is required to define a unique context; data is omitted since frame-of reference normalization only applies to the data block.
            type: array
            examples:
            - - KickOffPosition.X
              - KickOffPosition.Y
            items:
              type: string
        - kind:
            title: DateTime Reference Kind
            type: string
            description: The kind of reference, constant 'DateTime', for FrameOfReferenceDateTime.
            const: DateTime
          name:
            title: DateTime Name
            description: The name of the DateTime format and reference.
            type: string
            examples:
            - UTC
          persistableReference:
            title: DateTime Persistable Reference
            description: The self-contained, persistable reference string uniquely identifying DateTime reference.
            type: string
            examples:
            - '{"format":"yyyy-MM-ddTHH:mm:ssZ","timeZone":"UTC","type":"DTM"}'
          propertyNames:
            title: DateTime Property Names
            description: The list of property names, to which this meta data item provides DateTime context to. A full path like StructureA.PropertyB is required to define a unique context; data is omitted since frame-of reference normalization only applies to the data block.
            type: array
            examples:
            - - Acquisition.StartTime
              - Acquisition.EndTime
            items:
              type: string
        - kind:
            title: AzimuthReference Reference Kind
            type: string
            description: The kind of reference, constant 'AzimuthReference', for FrameOfReferenceAzimuthReference.
            const: AzimuthReference
          name:
            title: AzimuthReference Name
            description: The name of the CRS or the symbol/name of the unit.
            type: string
            examples:
            - TrueNorth
          persistableReference:
            title: AzimuthReference Persistable Reference
            description: The self-contained, persistable reference string uniquely identifying AzimuthReference.
            type: string
            examples:
            - '{"code":"TrueNorth","type":"AZR"}'
          propertyNames:
            title: AzimuthReference Property Names
            description: The list of property names, to which this meta data item provides AzimuthReference context to. A full path like StructureA.PropertyB is required to define a unique context; data is omitted since frame-of reference normalization only applies to the data block.
            type: array
            examples:
            - - Bearing
            items:
              type: string
    legal:
      title: Legal Tags
      description: The entity's legal tags and compliance status. The actual contents associated with the legal tags is managed by the Compliance Service.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/legal
      type: object
      properties:
        legaltags:
          title: Legal Tags
          description: The list of legal tags, which resolve to legal properties (like country of origin, export classification code, etc.) and rules with the help of the Compliance Service.
          type: array
          items:
            type: string
        otherRelevantDataCountries:
          title: Other Relevant Data Countries
          description: The list of other relevant data countries as an array of two-letter country codes, see https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2.
          type: array
          items:
            type: string
            pattern: ^[A-Z]{2}$
        status:
          title: Legal Status
          description: The legal status. Set by the system after evaluation against the compliance rules associated with the legaltags using the Compliance Service.
          type: string
          pattern: ^(compliant|uncompliant)$
      required:
      - legaltags
      - otherRelevantDataCountries
      additionalProperties: false
    ResourceHomeRegionID:
      type: string
      title: Resource Home Region ID
      description: The name of the home [cloud environment] region for this OSDU resource object.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceHomeRegionID
      pattern: ^[\w\-\.]+:reference-data\-\-OSDURegion:[\w\-\.\:\%]+:[0-9]*$
    ResourceHostRegionIDs:
      type: array
      title: Resource Host Region ID
      description: The name of the host [cloud environment] region(s) for this OSDU resource object.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceHostRegionIDs
      items:
        type: string
        pattern: ^[\w\-\.]+:reference-data\-\-OSDURegion:[\w\-\.\:\%]+:[0-9]*$
    ResourceCurationStatus:
      type: string
      title: Resource Curation Status
      description: Describes the current Curation status.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceCurationStatus
      pattern: ^[\w\-\.]+:reference-data\-\-ResourceCurationStatus:[\w\-\.\:\%]+:[0-9]*$
    ResourceLifecycleStatus:
      type: string
      title: Resource Lifecycle Status
      description: Describes the current Resource Lifecycle status.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceLifecycleStatus
      pattern: ^[\w\-\.]+:reference-data\-\-ResourceLifecycleStatus:[\w\-\.\:\%]+:[0-9]*$
    ResourceSecurityClassification:
      type: string
      title: Resource Security Classification
      description: Classifies the security level of the resource.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ResourceSecurityClassification
      pattern: ^[\w\-\.]+:reference-data\-\-ResourceSecurityClassification:[\w\-\.\:\%]+:[0-9]*$
    Source:
      type: string
      title: Data Source
      description: The entity that produced the record, or from which it is received; could be an organization, agency, system, internal team, or individual. For informational purposes only, the list of sources is not governed.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/Source
    ExistenceKind:
      type: string
      title: Existence Kind
      description: Where does this data resource sit in the cradle-to-grave span of its existence?
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractCommonResources.1.0.0.json#/properties/ExistenceKind
      pattern: ^[\w\-\.]+:reference-data\-\-ExistenceKind:[\w\-\.\:\%]+:[0-9]*$
    Datasets:
      type: array
      description: The record id, which identifies this OSDU File or dataset resource.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/Datasets
      items:
        type: string
        pattern: ^[\w\-\.]+:dataset\-\-[\w\-\.]+:[\w\-\.\:\%]+:[0-9]*$
    DDMSDatasets:
      type: array
      title: DDMS Datasets
      description: An array of references to content in Domain Data Management Services represented by this work-product-component. The references are formed as URI following https://www.rfc-editor.org/rfc/rfc3986#page-16. This property is exclusively populated by DDMSs. If a work-product-component is represented in more than one DDMS, DDMSs are obliged to find the specific reference by inspecting the URI's authority values matching the DDMS id.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/DDMSDatasets
      examples:
      - - urn://wddms-3/uuid:20840361-adc0-4842-999b-5639bd07bb38
        - eml://rddms-1/dataspace('demo/Volve')/resqml20.obj_ContinuousProperty(1615d8d2-2a2d-482c-885e-14225b89e90c)
      items:
        pattern: ^(([^:/?#]+):)(\/\/([^/?#]+))(\/[^?#]+)(\?([^#]*))?(#(.*))?
        type: string
    Artefacts:
      type: array
      description: An array of Artefacts - each artefact has a Role, Resource tuple. An artefact is distinct from the file, in the sense certain valuable information is generated during loading process (Artefact generation process). Examples include retrieving location data, performing an OCR which may result in the generation of artefacts which need to be preserved distinctly
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/Artefacts
      items:
        type: object
        title: Artefacts
        description: An array of Artefacts - each artefact has a Role, Resource tuple. An artefact is distinct from the file, in the sense certain valuable information is generated during loading process (Artefact generation process). Examples include retrieving location data, performing an OCR which may result in the generation of artefacts which need to be preserved distinctly
        properties:
          RoleID:
            type: string
            description: The record id of this artefact's role.
            pattern: ^[\w\-\.]+:reference-data\-\-ArtefactRole:[\w\-\.\:\%]+:[0-9]*$
          ResourceKind:
            type: string
            description: The kind or schema ID of the artefact. Resolvable with the Schema Service.
            pattern: ^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$
          ResourceID:
            type: string
            description: The SRN which identifies this OSDU Artefact resource.
            pattern: ^[\w\-\.]+:dataset\-\-[\w\-\.]+:[\w\-\.\:\%]+:[0-9]*$
    IsExtendedLoad:
      type: boolean
      description: A flag that indicates if the work product component is undergoing an extended load.  It reflects the fact that the work product component is in an early stage and may be updated before finalization.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/IsExtendedLoad
    IsDiscoverable:
      type: boolean
      description: A flag that indicates if the work product component is searchable, which means covered in the search index.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/IsDiscoverable
    TechnicalAssurances:
      type: array
      title: Technical Assurances
      description: 'Describes a record''s overall suitability for general business consumption based on data quality. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single preferred or definitive record by comparison with other records.'
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/TechnicalAssurances
      items:
        title: AbstractTechnicalAssurance
        description: Describes a record's overall suitability for general business consumption based on level of trust.
        type: object
        properties:
          TechnicalAssuranceTypeID:
            type: string
            title: Technical Assurance Type ID
            description: 'Describes a record''s overall suitability for general business consumption based on data quality. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single preferred or definitive record by comparison with other records.'
            examples:
            - 'namespace:reference-data--TechnicalAssuranceType:Trusted:'
            pattern: ^[\w\-\.]+:reference-data\-\-TechnicalAssuranceType:[\w\-\.\:\%]+:[0-9]*$
          Reviewers:
            type: array
            title: Reviewers
            description: The individuals, or roles, that reviewed and determined the technical assurance value
            examples:
            - - RoleTypeID: 'namespace:reference-data--ContactRoleType:AccountOwner:'
                DataGovernanceRoleTypeID: 'namespace:reference-data--DataGovernanceRoleType:SME:'
                WorkflowPersonaTypeID: 'namespace:reference-data--WorkflowPersonaType:SeismicProcessor:'
                OrganisationID: 'namespace:master-data--Organisation:SomeUniqueOrganisationID:'
                Name: John Smith
            items:
              title: Abstract Contact
              description: An object with properties that describe a specific person or other point-of-contact (like an email distribution list) that is relevant in this context (like a given data set or business project). The contact specified may be either internal or external to the organisation (something denoted via the Organisation object that is referenced). Note that some properties contain personally identifiable information, so it might not be appropriate to populate all properties in all scenarios.
              type: object
              properties:
                EmailAddress:
                  type: string
                  title: Email Address
                  description: Contact email address. Property may be left empty where it is inappropriate to provide personally identifiable information.
                  examples:
                  - support@company.com
                PhoneNumber:
                  type: string
                  title: Phone Number
                  description: Contact phone number. Property may be left empty where it is inappropriate to provide personally identifiable information.
                  examples:
                  - 1-555-281-5555
                RoleTypeID:
                  type: string
                  title: Role Type ID
                  description: The identifier of a reference value for the role of the contact within the associated organisation, such as Account owner, Sales Representative, Technical Support, Project Manager, Party Chief, Client Representative, Senior Observer.
                  pattern: ^[\w\-\.]+:reference-data\-\-ContactRoleType:[\w\-\.\:\%]+:[0-9]*$
                DataGovernanceRoleTypeID:
                  type: string
                  title: DataGovernanceRoleTypeID
                  description: The data governance role assigned to this contact if and only if the context has a data governance role (in context of TechnicalAssurance). The value is kept absent in all other cases.
                  pattern: ^[\w\-\.]+:reference-data\-\-DataGovernanceRoleType:[\w\-\.\:\%]+:[0-9]*$
                WorkflowPersonaTypeID:
                  type: string
                  title: WorkflowPersonaTypeID
                  description: The persona in context of workflows associated with this contact, as used in TechnicalAssurance.
                  pattern: ^[\w\-\.]+:reference-data\-\-WorkflowPersonaType:[\w\-\.\:\%]+:[0-9]*$
                Comment:
                  type: string
                  title: Comment
                  description: Additional information about the contact
                OrganisationID:
                  type: string
                  title: Organisation ID
                  description: Reference to the company the contact is associated with.
                  pattern: ^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$
                Name:
                  type: string
                  title: Name
                  description: Name of the individual contact. Property may be left empty where it is inappropriate to provide personally identifiable information.
          AcceptableUsage:
            type: array
            title: Acceptable Usage
            description: List of workflows and/or personas that the technical assurance value is valid for (e.g., This data is trusted for Seismic Processing)
            examples:
            - - WorkflowUsageTypeID: 'namespace:reference-data--WorkflowUsageType:SeismicProcessing:'
                WorkflowPersonaTypeID: 'namespace:reference-data--WorkflowPersonaType:SeismicProcessor:'
                DataQualityRuleSetID: 'namespace:reference-data--DataQualityRuleSet:SeismicProcessingQCRuleSet:'
                DataQualityID: namespace:work-product-component--DataQuality:6a433d16-07c8-4f4d-9ddc-5608e2ec4234:1562066077849221
                ValueChainStatusTypeID: 'namespace:reference-data--ValueChainStatusType:Exploration:'
            items:
              type: object
              title: AcceptableUsage
              description: Describes the workflows and/or personas that the technical assurance value is valid for (e.g., This data has a technical assurance property of trusted and it is suitable for Seismic Interpretation).
              properties:
                WorkflowUsageTypeID:
                  type: string
                  title: Workflow Usage Type ID
                  description: Name of the business activities, processes, and/or workflows that the record's technical assurance value is valid for.
                  examples:
                  - 'namespace:reference-data--WorkflowUsageType:SeismicProcessing:'
                  pattern: ^[\w\-\.]+:reference-data\-\-WorkflowUsageType:[\w\-\.\:\%]+:[0-9]*$
                WorkflowPersonaTypeID:
                  type: string
                  title: Workflow Persona Type ID
                  description: Name of the role or personas that the record's technical assurance value is valid for.
                  examples:
                  - 'namespace:reference-data--WorkflowPersonaType:SeismicProcessor:'
                  pattern: ^[\w\-\.]+:reference-data\-\-WorkflowPersonaType:[\w\-\.\:\%]+:[0-9]*$
                DataQualityRuleSetID:
                  type: string
                  title: Data Quality Rule Set ID
                  description: The DataQualityRuleSet, which had to pass successfully to achieve this level of technical assurance.
                  pattern: ^[\w\-\.]+:reference-data\-\-DataQualityRuleSet:[\w\-\.\:\%]+:[0-9]*$
                DataQualityID:
                  type: string
                  title: data Quality ID
                  description: The relationship to a work-product-component--DataQuality assessment record, which was used as the basis for this decision.
                  pattern: ^[\w\-\.]+:work-product-component\-\-DataQuality:[\w\-\.\:\%]+:[0-9]*$
                ValueChainStatusTypeID:
                  type: string
                  title: Value Chain Status Type ID
                  description: The stage of business where the record is acceptable for workflow usage.
                  pattern: ^[\w\-\.]+:reference-data\-\-ValueChainStatusType:[\w\-\.\:\%]+:[0-9]*$
          UnacceptableUsage:
            type: array
            title: Unacceptable Usage
            description: List of workflows and/or personas that the technical assurance value is not valid for (e.g., This data is not trusted for seismic interpretation)
            examples:
            - - WorkflowUsageTypeID: 'namespace:reference-data--WorkflowUsageType:SeismicInterpretation:'
                WorkflowPersonaTypeID: 'namespace:reference-data--WorkflowPersonaType:SeismicInterpreter:'
                DataQualityRuleSetID: 'namespace:reference-data--DataQualityRuleSet:SeismicInterpretationQCRuleSet:'
                DataQualityID: namespace:work-product-component--DataQuality:d79bf97c-ff7c-4b82-89b5-c88520c15017:1562066009929332
                ValueChainStatusTypeID: 'namespace:reference-data--ValueChainStatusType:FieldDevelopment:'
            items:
              type: object
              title: UnacceptableUsage
              description: Describes the workflows and/or personas that the technical assurance value is not valid for (e.g., This data has a technical assurance property of trusted, but it is not suitable for Seismic Interpretation).
              properties:
                WorkflowUsageTypeID:
                  type: string
                  title: Workflow Usage Type ID
                  description: Name of the business activities, processes, and/or workflows that the record's technical assurance value is not valid for.
                  examples:
                  - 'namespace:reference-data--WorkflowUsageType:SeismicProcessing:'
                  pattern: ^[\w\-\.]+:reference-data\-\-WorkflowUsageType:[\w\-\.\:\%]+:[0-9]*$
                WorkflowPersonaTypeID:
                  type: string
                  title: Workflow Persona Type ID
                  description: Name of the role or personas that the record is technical assurance value is not valid for.
                  examples:
                  - 'namespace:reference-data--WorkflowPersonaType:SeismicProcessor:'
                  pattern: ^[\w\-\.]+:reference-data\-\-WorkflowPersonaType:[\w\-\.\:\%]+:[0-9]*$
                DataQualityRuleSetID:
                  type: string
                  title: Data Quality Rule Set ID
                  description: The DataQualityRuleSet, which did not pass successfully to achieve this level of technical assurance.
                  pattern: ^[\w\-\.]+:reference-data\-\-DataQualityRuleSet:[\w\-\.\:\%]+:[0-9]*$
                DataQualityID:
                  type: string
                  title: data Quality ID
                  description: The relationship to a work-product-component--DataQuality assessment record, which was used as the basis for this decision.
                  pattern: ^[\w\-\.]+:work-product-component\-\-DataQuality:[\w\-\.\:\%]+:[0-9]*$
                ValueChainStatusTypeID:
                  type: string
                  title: Value Chain Status Type ID
                  description: The stage of business where the record is not acceptable for workflow usage.
                  pattern: ^[\w\-\.]+:reference-data\-\-ValueChainStatusType:[\w\-\.\:\%]+:[0-9]*$
          EffectiveDate:
            type: string
            title: Effective Date
            description: Date when the technical assurance determination for this record has taken place
            format: date
            examples:
            - '2020-02-13'
          Comment:
            type: string
            title: Comment
            description: Any additional context to support the determination of technical assurance
            examples:
            - This is free form text from reviewer, e.g. restrictions on use
        required:
        - TechnicalAssuranceTypeID
    NameAliases:
      type: array
      description: Alternative names, including historical, by which this work-product-component is/has been known (it should include all the identifiers).
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWPCGroupType.1.2.0.json#/properties/NameAliases
      items:
        title: AbstractAliasNames
        description: A list of alternative names for an object.  The preferred name is in a separate, scalar property.  It may or may not be repeated in the alias list, though a best practice is to include it if the list is present, but to omit the list if there are no other names.  Note that the abstract entity is an array so the $ref to it is a simple property reference.
        type: object
        properties:
          AliasName:
            type: string
            description: Alternative Name value of defined name type for an object.
          AliasNameTypeID:
            type: string
            description: A classification of alias names such as by role played or type of source, such as regulatory name, regulatory code, company code, international standard name, etc.
            pattern: ^[\w\-\.]+:reference-data\-\-AliasNameType:[\w\-\.\:\%]+:[0-9]*$
          DefinitionOrganisationID:
            type: string
            description: The StandardsOrganisation (reference-data) or Organisation (master-data) that provided the name (the source).
            pattern: ^[\w\-\.]+:(reference-data\-\-StandardsOrganisation|master-data\-\-Organisation):[\w\-\.\:\%]+:[0-9]*$
          EffectiveDateTime:
            type: string
            description: The date and time when an alias name becomes effective.
            format: date-time
          TerminationDateTime:
            type: string
            description: The data and time when an alias name is no longer in effect.
            format: date-time
    Name:
      type: string
      description: Name
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/Name
    Description:
      type: string
      description: Description.  Summary of the work product component.  Not the same as Remark which captures thoughts of creator about the wpc.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/Description
    CreationDateTime:
      type: string
      description: Date that a resource (work  product component here) is formed outside of OSDU before loading (e.g. publication date).
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/CreationDateTime
      format: date-time
    Tags:
      type: array
      description: Array of key words to identify the work product, especially to help in search.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/Tags
      items:
        type: string
    SpatialPoint:
      title: AbstractSpatialLocation
      description: A centroid point that reflects the locale of the content of the work product component (location of the subject matter).
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/SpatialPoint
      type: object
      properties:
        SpatialLocationCoordinatesDate:
          type: string
          description: Date when coordinates were measured or retrieved.
          format: date-time
        QuantitativeAccuracyBandID:
          type: string
          description: An approximate quantitative assessment of the quality of a location (accurate to > 500 m (i.e. not very accurate)), to < 1 m, etc.
          pattern: ^[\w\-\.]+:reference-data\-\-QuantitativeAccuracyBand:[\w\-\.\:\%]+:[0-9]*$
        QualitativeSpatialAccuracyTypeID:
          type: string
          description: A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.
          pattern: ^[\w\-\.]+:reference-data\-\-QualitativeSpatialAccuracyType:[\w\-\.\:\%]+:[0-9]*$
        CoordinateQualityCheckPerformedBy:
          type: string
          description: The user who performed the Quality Check.
        CoordinateQualityCheckDateTime:
          type: string
          description: The date of the Quality Check.
          format: date-time
        CoordinateQualityCheckRemarks:
          type: array
          description: Freetext remarks on Quality Check.
          items:
            type: string
        AsIngestedCoordinates:
          title: As Ingested Coordinates
          description: The original or 'as ingested' coordinates (Point, MultiPoint, LineString, MultiLineString, Polygon or MultiPolygon). The name 'AsIngestedCoordinates' was chosen to contrast it to 'OriginalCoordinates', which carries the uncertainty whether any coordinate operations took place before ingestion. In cases where the original CRS is different from the as-ingested CRS, the AppliedOperations can also contain the list of operations applied to the coordinate prior to ingestion. The data structure is similar to GeoJSON FeatureCollection, however in a CRS context explicitly defined within the AbstractAnyCrsFeatureCollection. The coordinate sequence follows GeoJSON standard, i.e. 'eastward/longitude', 'northward/latitude' {, 'upward/height' unless overridden by an explicit direction in the AsIngestedCoordinates.VerticalCoordinateReferenceSystemID}.
          type: object
          required:
          - type
          - persistableReferenceCrs
          - features
          properties:
            type:
              type: string
              enum:
              - AnyCrsFeatureCollection
            CoordinateReferenceSystemID:
              title: Coordinate Reference System ID
              description: The CRS reference into the CoordinateReferenceSystem catalog.
              type: string
              pattern: ^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$
              examples:
              - 'namespace:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::32021_EPSG::15851:'
            VerticalCoordinateReferenceSystemID:
              title: Vertical Coordinate Reference System ID
              description: The explicit VerticalCRS reference into the CoordinateReferenceSystem catalog. This property stays empty for 2D geometries. Absent or empty values for 3D geometries mean the context may be provided by a CompoundCRS in 'CoordinateReferenceSystemID' or implicitly EPSG:5714 MSL height
              type: string
              pattern: ^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$
              examples:
              - 'namespace:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5714:'
            VerticalUnitID:
              title: Vertical Unit ID
              description: The explicit vertical unit ID, referring to a reference-data--UnitOfMeasure record; this is only required for features containing 3-dimensional coordinates and undefined vertical CoordinateReferenceSystems; if a VerticalCoordinateReferenceSystemID is populated, the VerticalUnitID is given by the VerticalCoordinateReferenceSystemID's data.CoordinateSystem.VerticalAxisUnitID. The VerticalUnitID definition overrides any self-contained definition in persistableReferenceUnitZ.
              type: string
              pattern: ^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$
              examples:
              - 'namespace:reference-data--UnitOfMeasure:m:'
            persistableReferenceCrs:
              type: string
              title: CRS Reference
              description: The CRS reference as persistableReference string. If populated, the CoordinateReferenceSystemID takes precedence.
              examples:
              - '{"authCode":{"auth":"OSDU","code":"32021079"},"lateBoundCRS":{"authCode":{"auth":"EPSG","code":"32021"},"name":"NAD_1927_StatePlane_North_Dakota_South_FIPS_3302","type":"LBC","ver":"PE_10_9_1","wkt":"PROJCS[\"NAD_1927_StatePlane_North_Dakota_South_FIPS_3302\",GEOGCS[\"GCS_North_American_1927\",DATUM[\"D_North_American_1927\",SPHEROID[\"Clarke_1866\",6378206.4,294.9786982]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Lambert_Conformal_Conic\"],PARAMETER[\"False_Easting\",2000000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",-100.5],PARAMETER[\"Standard_Parallel_1\",46.18333333333333],PARAMETER[\"Standard_Parallel_2\",47.48333333333333],PARAMETER[\"Latitude_Of_Origin\",45.66666666666666],UNIT[\"Foot_US\",0.3048006096012192],AUTHORITY[\"EPSG\",32021]]"},"name":"NAD27 * OGP-Usa Conus / North Dakota CS27 South zone [32021,15851]","singleCT":{"authCode":{"auth":"EPSG","code":"15851"},"name":"NAD_1927_To_WGS_1984_79_CONUS","type":"ST","ver":"PE_10_9_1","wkt":"GEOGTRAN[\"NAD_1927_To_WGS_1984_79_CONUS\",GEOGCS[\"GCS_North_American_1927\",DATUM[\"D_North_American_1927\",SPHEROID[\"Clarke_1866\",6378206.4,294.9786982]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],GEOGCS[\"GCS_WGS_1984\",DATUM[\"D_WGS_1984\",SPHEROID[\"WGS_1984\",6378137.0,298.257223563]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],METHOD[\"NADCON\"],PARAMETER[\"Dataset_conus\",0.0],OPERATIONACCURACY[5.0],AUTHORITY[\"EPSG\",15851]]"},"type":"EBC","ver":"PE_10_9_1"}'
            persistableReferenceVerticalCrs:
              type: string
              title: Vertical CRS Reference
              description: The VerticalCRS reference as persistableReference string. If populated, the VerticalCoordinateReferenceSystemID takes precedence. The property is null or empty for 2D geometries. For 3D geometries and absent or null persistableReferenceVerticalCrs the vertical CRS is either provided via persistableReferenceCrs's CompoundCRS or it is implicitly defined as EPSG:5714 MSL height.
              examples:
              - '{"authCode":{"auth":"EPSG","code":"5714"},"name":"MSL_Height","type":"LBC","ver":"PE_10_9_1","wkt":"VERTCS[\"MSL_Height\",VDATUM[\"Mean_Sea_Level\"],PARAMETER[\"Vertical_Shift\",0.0],PARAMETER[\"Direction\",1.0],UNIT[\"Meter\",1.0],AUTHORITY[\"EPSG\",5714]]"}'
            persistableReferenceUnitZ:
              type: string
              title: Z-Unit Reference
              description: The unit of measure for the Z-axis (only for 3-dimensional coordinates, where the CRS does not describe the vertical unit). Note that the direction is upwards positive, i.e. Z means height.
              examples:
              - '{"scaleOffset":{"scale":1.0,"offset":0.0},"symbol":"m","baseMeasurement":{"ancestry":"Length","type":"UM"},"type":"USO"}'
            features:
              type: array
              items:
                title: AnyCrsGeoJSON Feature
                type: object
                required:
                - type
                - properties
                - geometry
                properties:
                  type:
                    type: string
                    enum:
                    - AnyCrsFeature
                  properties:
                    oneOf:
                    - type: 'null'
                    - type: object
                  geometry:
                    oneOf:
                    - type: 'null'
                    - title: AnyCrsGeoJSON Point
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - AnyCrsPoint
                        coordinates:
                          type: array
                          minItems: 2
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: AnyCrsGeoJSON LineString
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - AnyCrsLineString
                        coordinates:
                          type: array
                          minItems: 2
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: AnyCrsGeoJSON Polygon
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - AnyCrsPolygon
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: AnyCrsGeoJSON MultiPoint
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - AnyCrsMultiPoint
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: AnyCrsGeoJSON MultiLineString
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - AnyCrsMultiLineString
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: AnyCrsGeoJSON MultiPolygon
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - AnyCrsMultiPolygon
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: AnyCrsGeoJSON GeometryCollection
                      type: object
                      required:
                      - type
                      - geometries
                      properties:
                        type:
                          type: string
                          enum:
                          - AnyCrsGeometryCollection
                        geometries:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                  bbox:
                    type: array
                    minItems: 4
                    items:
                      type: number
            bbox:
              type: array
              minItems: 4
              items:
                type: number
        Wgs84Coordinates:
          description: The normalized coordinates (Point, MultiPoint, LineString, MultiLineString, Polygon or MultiPolygon) based on WGS 84 (EPSG:4326 for 2-dimensional coordinates, EPSG:4326 + EPSG:5714 (MSL) for 3-dimensional coordinates). This derived coordinate representation is intended for global discoverability only. The schema of this substructure is identical to the GeoJSON FeatureCollection https://geojson.org/schema/FeatureCollection.json. The coordinate sequence follows GeoJSON standard, i.e. longitude, latitude {, height}
          title: WGS 84 Coordinates
          type: object
          required:
          - type
          - features
          properties:
            type:
              type: string
              enum:
              - FeatureCollection
            features:
              type: array
              items:
                title: GeoJSON Feature
                type: object
                required:
                - type
                - properties
                - geometry
                properties:
                  type:
                    type: string
                    enum:
                    - Feature
                  properties:
                    oneOf:
                    - type: 'null'
                    - type: object
                  geometry:
                    oneOf:
                    - type: 'null'
                    - title: GeoJSON Point
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - Point
                        coordinates:
                          type: array
                          minItems: 2
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: GeoJSON LineString
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - LineString
                        coordinates:
                          type: array
                          minItems: 2
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: GeoJSON Polygon
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - Polygon
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: GeoJSON MultiPoint
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - MultiPoint
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: GeoJSON MultiLineString
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - MultiLineString
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: GeoJSON MultiPolygon
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - MultiPolygon
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: GeoJSON GeometryCollection
                      type: object
                      required:
                      - type
                      - geometries
                      properties:
                        type:
                          type: string
                          enum:
                          - GeometryCollection
                        geometries:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                  bbox:
                    type: array
                    minItems: 4
                    items:
                      type: number
            bbox:
              type: array
              minItems: 4
              items:
                type: number
        AppliedOperations:
          type: array
          title: Operations Applied
          description: The audit trail of operations applied to the coordinates from the original state to the current state. The list may contain operations applied prior to ingestion as well as the operations applied to produce the Wgs84Coordinates. The text elements refer to ESRI style CRS and Transformation names, which may have to be translated to EPSG standard names.
          examples:
          - - conversion from ED_1950_UTM_Zone_31N to GCS_European_1950; 1 points converted
            - transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_24; 1 points successfully transformed
          items:
            type: string
        SpatialParameterTypeID:
          type: string
          description: A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).
          pattern: ^[\w\-\.]+:reference-data\-\-SpatialParameterType:[\w\-\.\:\%]+:[0-9]*$
        SpatialGeometryTypeID:
          type: string
          description: Indicates the expected look of the SpatialParameterType, e.g. Point, MultiPoint, LineString, MultiLineString, Polygon, MultiPolygon. The value constrains the type of geometries in the GeoJSON Wgs84Coordinates and AsIngestedCoordinates.
          pattern: ^[\w\-\.]+:reference-data\-\-SpatialGeometryType:[\w\-\.\:\%]+:[0-9]*$
    SpatialArea:
      title: AbstractSpatialLocation
      description: A polygon boundary that reflects the locale of the content of the work product component (location of the subject matter).
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/SpatialArea
      type: object
      properties:
        SpatialLocationCoordinatesDate:
          type: string
          description: Date when coordinates were measured or retrieved.
          format: date-time
        QuantitativeAccuracyBandID:
          type: string
          description: An approximate quantitative assessment of the quality of a location (accurate to > 500 m (i.e. not very accurate)), to < 1 m, etc.
          pattern: ^[\w\-\.]+:reference-data\-\-QuantitativeAccuracyBand:[\w\-\.\:\%]+:[0-9]*$
        QualitativeSpatialAccuracyTypeID:
          type: string
          description: A qualitative description of the quality of a spatial location, e.g. unverifiable, not verified, basic validation.
          pattern: ^[\w\-\.]+:reference-data\-\-QualitativeSpatialAccuracyType:[\w\-\.\:\%]+:[0-9]*$
        CoordinateQualityCheckPerformedBy:
          type: string
          description: The user who performed the Quality Check.
        CoordinateQualityCheckDateTime:
          type: string
          description: The date of the Quality Check.
          format: date-time
        CoordinateQualityCheckRemarks:
          type: array
          description: Freetext remarks on Quality Check.
          items:
            type: string
        AsIngestedCoordinates:
          title: As Ingested Coordinates
          description: The original or 'as ingested' coordinates (Point, MultiPoint, LineString, MultiLineString, Polygon or MultiPolygon). The name 'AsIngestedCoordinates' was chosen to contrast it to 'OriginalCoordinates', which carries the uncertainty whether any coordinate operations took place before ingestion. In cases where the original CRS is different from the as-ingested CRS, the AppliedOperations can also contain the list of operations applied to the coordinate prior to ingestion. The data structure is similar to GeoJSON FeatureCollection, however in a CRS context explicitly defined within the AbstractAnyCrsFeatureCollection. The coordinate sequence follows GeoJSON standard, i.e. 'eastward/longitude', 'northward/latitude' {, 'upward/height' unless overridden by an explicit direction in the AsIngestedCoordinates.VerticalCoordinateReferenceSystemID}.
          type: object
          required:
          - type
          - persistableReferenceCrs
          - features
          properties:
            type:
              type: string
              enum:
              - AnyCrsFeatureCollection
            CoordinateReferenceSystemID:
              title: Coordinate Reference System ID
              description: The CRS reference into the CoordinateReferenceSystem catalog.
              type: string
              pattern: ^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$
              examples:
              - 'namespace:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::32021_EPSG::15851:'
            VerticalCoordinateReferenceSystemID:
              title: Vertical Coordinate Reference System ID
              description: The explicit VerticalCRS reference into the CoordinateReferenceSystem catalog. This property stays empty for 2D geometries. Absent or empty values for 3D geometries mean the context may be provided by a CompoundCRS in 'CoordinateReferenceSystemID' or implicitly EPSG:5714 MSL height
              type: string
              pattern: ^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$
              examples:
              - 'namespace:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5714:'
            VerticalUnitID:
              title: Vertical Unit ID
              description: The explicit vertical unit ID, referring to a reference-data--UnitOfMeasure record; this is only required for features containing 3-dimensional coordinates and undefined vertical CoordinateReferenceSystems; if a VerticalCoordinateReferenceSystemID is populated, the VerticalUnitID is given by the VerticalCoordinateReferenceSystemID's data.CoordinateSystem.VerticalAxisUnitID. The VerticalUnitID definition overrides any self-contained definition in persistableReferenceUnitZ.
              type: string
              pattern: ^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$
              examples:
              - 'namespace:reference-data--UnitOfMeasure:m:'
            persistableReferenceCrs:
              type: string
              title: CRS Reference
              description: The CRS reference as persistableReference string. If populated, the CoordinateReferenceSystemID takes precedence.
              examples:
              - '{"authCode":{"auth":"OSDU","code":"32021079"},"lateBoundCRS":{"authCode":{"auth":"EPSG","code":"32021"},"name":"NAD_1927_StatePlane_North_Dakota_South_FIPS_3302","type":"LBC","ver":"PE_10_9_1","wkt":"PROJCS[\"NAD_1927_StatePlane_North_Dakota_South_FIPS_3302\",GEOGCS[\"GCS_North_American_1927\",DATUM[\"D_North_American_1927\",SPHEROID[\"Clarke_1866\",6378206.4,294.9786982]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],PROJECTION[\"Lambert_Conformal_Conic\"],PARAMETER[\"False_Easting\",2000000.0],PARAMETER[\"False_Northing\",0.0],PARAMETER[\"Central_Meridian\",-100.5],PARAMETER[\"Standard_Parallel_1\",46.18333333333333],PARAMETER[\"Standard_Parallel_2\",47.48333333333333],PARAMETER[\"Latitude_Of_Origin\",45.66666666666666],UNIT[\"Foot_US\",0.3048006096012192],AUTHORITY[\"EPSG\",32021]]"},"name":"NAD27 * OGP-Usa Conus / North Dakota CS27 South zone [32021,15851]","singleCT":{"authCode":{"auth":"EPSG","code":"15851"},"name":"NAD_1927_To_WGS_1984_79_CONUS","type":"ST","ver":"PE_10_9_1","wkt":"GEOGTRAN[\"NAD_1927_To_WGS_1984_79_CONUS\",GEOGCS[\"GCS_North_American_1927\",DATUM[\"D_North_American_1927\",SPHEROID[\"Clarke_1866\",6378206.4,294.9786982]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],GEOGCS[\"GCS_WGS_1984\",DATUM[\"D_WGS_1984\",SPHEROID[\"WGS_1984\",6378137.0,298.257223563]],PRIMEM[\"Greenwich\",0.0],UNIT[\"Degree\",0.0174532925199433]],METHOD[\"NADCON\"],PARAMETER[\"Dataset_conus\",0.0],OPERATIONACCURACY[5.0],AUTHORITY[\"EPSG\",15851]]"},"type":"EBC","ver":"PE_10_9_1"}'
            persistableReferenceVerticalCrs:
              type: string
              title: Vertical CRS Reference
              description: The VerticalCRS reference as persistableReference string. If populated, the VerticalCoordinateReferenceSystemID takes precedence. The property is null or empty for 2D geometries. For 3D geometries and absent or null persistableReferenceVerticalCrs the vertical CRS is either provided via persistableReferenceCrs's CompoundCRS or it is implicitly defined as EPSG:5714 MSL height.
              examples:
              - '{"authCode":{"auth":"EPSG","code":"5714"},"name":"MSL_Height","type":"LBC","ver":"PE_10_9_1","wkt":"VERTCS[\"MSL_Height\",VDATUM[\"Mean_Sea_Level\"],PARAMETER[\"Vertical_Shift\",0.0],PARAMETER[\"Direction\",1.0],UNIT[\"Meter\",1.0],AUTHORITY[\"EPSG\",5714]]"}'
            persistableReferenceUnitZ:
              type: string
              title: Z-Unit Reference
              description: The unit of measure for the Z-axis (only for 3-dimensional coordinates, where the CRS does not describe the vertical unit). Note that the direction is upwards positive, i.e. Z means height.
              examples:
              - '{"scaleOffset":{"scale":1.0,"offset":0.0},"symbol":"m","baseMeasurement":{"ancestry":"Length","type":"UM"},"type":"USO"}'
            features:
              type: array
              items:
                title: AnyCrsGeoJSON Feature
                type: object
                required:
                - type
                - properties
                - geometry
                properties:
                  type:
                    type: string
                    enum:
                    - AnyCrsFeature
                  properties:
                    oneOf:
                    - type: 'null'
                    - type: object
                  geometry:
                    oneOf:
                    - type: 'null'
                    - title: AnyCrsGeoJSON Point
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - AnyCrsPoint
                        coordinates:
                          type: array
                          minItems: 2
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: AnyCrsGeoJSON LineString
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - AnyCrsLineString
                        coordinates:
                          type: array
                          minItems: 2
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: AnyCrsGeoJSON Polygon
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - AnyCrsPolygon
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: AnyCrsGeoJSON MultiPoint
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - AnyCrsMultiPoint
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: AnyCrsGeoJSON MultiLineString
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - AnyCrsMultiLineString
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: AnyCrsGeoJSON MultiPolygon
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - AnyCrsMultiPolygon
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: AnyCrsGeoJSON GeometryCollection
                      type: object
                      required:
                      - type
                      - geometries
                      properties:
                        type:
                          type: string
                          enum:
                          - AnyCrsGeometryCollection
                        geometries:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                  bbox:
                    type: array
                    minItems: 4
                    items:
                      type: number
            bbox:
              type: array
              minItems: 4
              items:
                type: number
        Wgs84Coordinates:
          description: The normalized coordinates (Point, MultiPoint, LineString, MultiLineString, Polygon or MultiPolygon) based on WGS 84 (EPSG:4326 for 2-dimensional coordinates, EPSG:4326 + EPSG:5714 (MSL) for 3-dimensional coordinates). This derived coordinate representation is intended for global discoverability only. The schema of this substructure is identical to the GeoJSON FeatureCollection https://geojson.org/schema/FeatureCollection.json. The coordinate sequence follows GeoJSON standard, i.e. longitude, latitude {, height}
          title: WGS 84 Coordinates
          type: object
          required:
          - type
          - features
          properties:
            type:
              type: string
              enum:
              - FeatureCollection
            features:
              type: array
              items:
                title: GeoJSON Feature
                type: object
                required:
                - type
                - properties
                - geometry
                properties:
                  type:
                    type: string
                    enum:
                    - Feature
                  properties:
                    oneOf:
                    - type: 'null'
                    - type: object
                  geometry:
                    oneOf:
                    - type: 'null'
                    - title: GeoJSON Point
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - Point
                        coordinates:
                          type: array
                          minItems: 2
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: GeoJSON LineString
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - LineString
                        coordinates:
                          type: array
                          minItems: 2
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: GeoJSON Polygon
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - Polygon
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: GeoJSON MultiPoint
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - MultiPoint
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: GeoJSON MultiLineString
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - MultiLineString
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: GeoJSON MultiPolygon
                      type: object
                      required:
                      - type
                      - coordinates
                      properties:
                        type:
                          type: string
                          enum:
                          - MultiPolygon
                        coordinates:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                    - title: GeoJSON GeometryCollection
                      type: object
                      required:
                      - type
                      - geometries
                      properties:
                        type:
                          type: string
                          enum:
                          - GeometryCollection
                        geometries:
                          type: array
                          items: {}
                        bbox:
                          type: array
                          minItems: 4
                          items: {}
                  bbox:
                    type: array
                    minItems: 4
                    items:
                      type: number
            bbox:
              type: array
              minItems: 4
              items:
                type: number
        AppliedOperations:
          type: array
          title: Operations Applied
          description: The audit trail of operations applied to the coordinates from the original state to the current state. The list may contain operations applied prior to ingestion as well as the operations applied to produce the Wgs84Coordinates. The text elements refer to ESRI style CRS and Transformation names, which may have to be translated to EPSG standard names.
          examples:
          - - conversion from ED_1950_UTM_Zone_31N to GCS_European_1950; 1 points converted
            - transformation GCS_European_1950 to GCS_WGS_1984 using ED_1950_To_WGS_1984_24; 1 points successfully transformed
          items:
            type: string
        SpatialParameterTypeID:
          type: string
          description: A type of spatial representation of an object, often general (e.g. an Outline, which could be applied to Field, Reservoir, Facility, etc.) or sometimes specific (e.g. Onshore Outline, State Offshore Outline, Federal Offshore Outline, 3 spatial representations that may be used by Countries).
          pattern: ^[\w\-\.]+:reference-data\-\-SpatialParameterType:[\w\-\.\:\%]+:[0-9]*$
        SpatialGeometryTypeID:
          type: string
          description: Indicates the expected look of the SpatialParameterType, e.g. Point, MultiPoint, LineString, MultiLineString, Polygon, MultiPolygon. The value constrains the type of geometries in the GeoJSON Wgs84Coordinates and AsIngestedCoordinates.
          pattern: ^[\w\-\.]+:reference-data\-\-SpatialGeometryType:[\w\-\.\:\%]+:[0-9]*$
    GeoContexts:
      type: array
      description: List of geographic entities which provide context to the WPC.  This may include multiple types or multiple values of the same type.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/GeoContexts
      items:
        title: AbstractGeoContext
        description: A geographic context to an entity. It can be either a reference to a GeoPoliticalEntity, Basin, Field, Play or Prospect.
        oneOf:
        - GeoPoliticalEntityID:
            type: string
            description: Reference to GeoPoliticalEntity.
            pattern: ^[\w\-\.]+:master-data\-\-GeoPoliticalEntity:[\w\-\.\:\%]+:[0-9]*$
          GeoTypeID:
            type: string
            description: The GeoPoliticalEntityType reference of the GeoPoliticalEntity (via GeoPoliticalEntityID) for application convenience.
            pattern: ^[\w\-\.]+:reference-data\-\-GeoPoliticalEntityType:[\w\-\.\:\%]+:[0-9]*$
        - BasinID:
            type: string
            description: Reference to Basin.
            pattern: ^[\w\-\.]+:master-data\-\-Basin:[\w\-\.\:\%]+:[0-9]*$
          GeoTypeID:
            type: string
            description: The BasinType reference of the Basin (via BasinID) for application convenience.
            pattern: ^[\w\-\.]+:reference-data\-\-BasinType:[\w\-\.\:\%]+:[0-9]*$
        - FieldID:
            type: string
            description: Reference to Field.
            pattern: ^[\w\-\.]+:master-data\-\-Field:[\w\-\.\:\%]+:[0-9]*$
          GeoTypeID:
            type: string
            const: Field
            description: The fixed type 'Field' for this AbstractGeoFieldContext.
        - PlayID:
            type: string
            description: Reference to the play.
            pattern: ^[\w\-\.]+:master-data\-\-Play:[\w\-\.\:\%]+:[0-9]*$
          GeoTypeID:
            type: string
            description: The PlayType reference of the Play (via PlayID) for application convenience.
            pattern: ^[\w\-\.]+:reference-data\-\-PlayType:[\w\-\.\:\%]+:[0-9]*$
        - ProspectID:
            type: string
            description: Reference to the prospect.
            pattern: ^[\w\-\.]+:master-data\-\-Prospect:[\w\-\.\:\%]+:[0-9]*$
          GeoTypeID:
            type: string
            description: The ProspectType reference of the Prospect (via ProspectID) for application convenience.
            pattern: ^[\w\-\.]+:reference-data\-\-ProspectType:[\w\-\.\:\%]+:[0-9]*$
    SubmitterName:
      type: string
      description: Name of the person that first submitted the work product component to OSDU.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/SubmitterName
    BusinessActivities:
      type: array
      description: Array of business processes/workflows that the work product component has been through (ex. well planning, exploration).
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/BusinessActivities
      items:
        type: string
    AuthorIDs:
      type: array
      title: Author IDs
      description: Array of Authors' names of the work product component.  Could be a person or company entity.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/AuthorIDs
      items:
        type: string
    LineageAssertions:
      type: array
      description: Defines relationships with other objects (any kind of Resource) upon which this work product component depends.  The assertion is directed only from the asserting WPC to ancestor objects, not children.  It should not be used to refer to files or artefacts within the WPC -- the association within the WPC is sufficient and Artefacts are actually children of the main WPC file. They should be recorded in the data.Artefacts[] array.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractWorkProductComponent.1.1.0.json#/properties/LineageAssertions
      items:
        type: object
        title: LineageAssertion
        description: Defines relationships with other objects (any kind of Resource) upon which this work product component depends.  The assertion is directed only from the asserting WPC to ancestor objects, not children.  It should not be used to refer to files or artefacts within the WPC -- the association within the WPC is sufficient and Artefacts are actually children of the main WPC file. They should be recorded in the data.Artefacts[] array.
        properties:
          ID:
            type: string
            description: The object reference identifying the DIRECT, INDIRECT, REFERENCE dependency.
            pattern: ^[\w\-\.]+:[\w\-\.]+:[\w\-\.\:\%]+:[0-9]*$
          LineageRelationshipType:
            type: string
            description: Used by LineageAssertion to describe the nature of the line of descent of a work product component from a prior Resource, such as DIRECT, INDIRECT, REFERENCE.  It is not for proximity (number of nodes away), it is not to cover all the relationships in a full ontology or graph, and it is not to describe the type of activity that created the asserting WPC.  LineageAssertion does not encompass a full provenance, process history, or activity model.
            pattern: ^[\w\-\.]+:reference-data\-\-LineageRelationshipType:[\w\-\.\:\%]+:[0-9]*$
    WellboreID:
      type: string
      format: uri
      description: The Wellbore where the Well Log Work Product Component was recorded In OSDU this is a record id matching ^[\w\-\.]+:master-data\-\-Wellbore:[\w\-\.\:\%]+:[0-9]*$; here it is the NGSI-LD id of the Wellbore entity (urn:ngsi-ld:Wellbore:<namespace>:<code>).
      x-ngsi:
        type: Relationship
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/WellboreID
    WellLogClassID:
      type: string
      title: Well Log Class ID
      description: Identifies the WellLogClass or business domain of this Well Log and associated set of curves. Examples include, Petrophysical Logs, Drilling Logs and Production Logs.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/WellLogClassID
      pattern: ^[\w\-\.]+:reference-data\-\-WellLogClass:[\w\-\.\:\%]+:[0-9]*$
    WellLogTypeID:
      type: string
      description: Well Log Type short Description such as Raw; Evaluated; Composite;....
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/WellLogTypeID
      pattern: ^[\w\-\.]+:reference-data\-\-LogType:[\w\-\.\:\%]+:[0-9]*$
    NullValue:
      type: string
      title: Null Value
      description: The value used within curves to indicate there is no data over specific depth ranges.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/NullValue
      examples:
      - -999.25
    LogServiceDateInterval:
      type: object
      title: LogServiceDateInterval
      description: 'An interval built from two nested values : StartDate and EndDate. It applies to the whole log services and may apply to composite logs as [start of the first run job] and [end of the last run job]Log Service Date'
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/LogServiceDateInterval
      properties:
        StartDate:
          type: string
          description: Date of entering the wellbore with logging tools before the first logging run.
          format: date-time
        EndDate:
          type: string
          description: Date of removing tool from wellbore after the final logging run.
          format: date-time
    ActivityType:
      type: string
      description: General method or circumstance of logging - MWD, completion, etc. This is free text string. Use the Use Well Log Acquisition schema `LogRuns[].ConveyanceMethodID` property where possible to capture the conveyance method.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/ActivityType
    VerticalMeasurement:
      title: AbstractFacilityVerticalMeasurement
      description: The vertical measurement reference for the log curves, which defines the vertical reference datum for the logged depths. Either VerticalMeasurement or VerticalMeasurementID are populated.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/VerticalMeasurement
      type: object
      properties:
        EffectiveDateTime:
          type: string
          description: The date and time at which a vertical measurement instance becomes effective.
          format: date-time
        VerticalMeasurement:
          type: number
          description: The value of the elevation or depth. Depth is positive downwards from a vertical reference or geodetic datum along a path, which can be vertical; elevation is positive upwards from a geodetic datum along a vertical path. Either can be negative.
        TerminationDateTime:
          type: string
          description: The date and time at which a vertical measurement instance is no longer in effect.
          format: date-time
        VerticalMeasurementTypeID:
          type: string
          description: Specifies the type of vertical measurement (TD, Plugback, Kickoff, Drill Floor, Rotary Table...).
          pattern: ^[\w\-\.]+:reference-data\-\-VerticalMeasurementType:[\w\-\.\:\%]+:[0-9]*$
        VerticalMeasurementPathID:
          type: string
          description: Specifies Measured Depth, True Vertical Depth, or Elevation.
          pattern: ^[\w\-\.]+:reference-data\-\-VerticalMeasurementPath:[\w\-\.\:\%]+:[0-9]*$
        VerticalMeasurementSourceID:
          type: string
          description: Specifies Driller vs Logger.
          pattern: ^[\w\-\.]+:reference-data\-\-VerticalMeasurementSource:[\w\-\.\:\%]+:[0-9]*$
        WellboreTVDTrajectoryID:
          type: string
          description: Specifies what directional survey or wellpath was used to calculate the TVD.
          pattern: ^[\w\-\.]+:work-product-component\-\-WellboreTrajectory:[\w\-\.\:\%]+:[0-9]*$
        VerticalMeasurementUnitOfMeasureID:
          type: string
          description: The unit of measure for the vertical measurement. If a unit of measure and a vertical CRS are provided, the unit of measure provided is taken over the unit of measure from the CRS.
          pattern: ^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$
        VerticalCRSID:
          type: string
          description: A vertical coordinate reference system defines the origin for height or depth values. It is expected that either VerticalCRSID or VerticalReferenceID reference is provided in a given vertical measurement array object, but not both.
          pattern: ^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$
        VerticalReferenceID:
          type: string
          description: The reference point from which the relative vertical measurement is made. This is only populated if the measurement has no VerticalCRSID specified. The value entered must match the VerticalMeasurementID for another vertical measurement array element in Wellbore or Well or in a related parent facility. The relationship should be  declared explicitly in VerticalReferenceEntityID. Any chain of measurements must ultimately resolve to a Vertical CRS. It is expected that a VerticalCRSID or a VerticalReferenceID is provided in a given vertical measurement array object, but not both.
        VerticalReferenceEntityID:
          type: string
          description: This relationship identifies the entity (aka record) in which the VerticalReferenceID is found; It could be a different OSDU entity or a self-reference. For example, a Wellbore VerticalMeasurement may reference a member of a VerticalMeasurements[] array in its parent Well record. Alternatively, VerticalReferenceEntityID may be populated with the ID of its own Wellbore record to make explicit that VerticalReferenceID is intended to be found in this record, not another.
          pattern: ^[\w\-\.]+:(master-data\-\-Wellbore|master-data\-\-Well|master-data\-\-Rig):[\w\-\.\:\%]+:[0-9]*$
        VerticalMeasurementDescription:
          type: string
          description: Text which describes a vertical measurement in detail.
    Curves:
      type: array
      items:
        type: object
        title: Curves
        description: A curve is a data type that is represented by a series of digits, and are commonly displayed as a continuous line or a series of points referenced to the WellLog reference curve.   A WellLog commonly contains multiple curves.
        properties:
          CurveID:
            type: string
            description: The ID of the Well Log Curve
          DateStamp:
            type: string
            description: Date curve was created in the database
            format: date-time
          CurveQuality:
            type: string
            description: The Quality of the Log Curve.
          InterpreterName:
            type: string
            description: The name of person who generated, improved or QC'd this Log Curve.  This excludes the name of the person who loaded or ingested the data.
          IsRegularlySampled:
            type: boolean
            title: Is Regularly Sampled
            description: Indicates if the curve is regularly or irregularly sampled. Not to be confused with the `data.IsRegular` attribute at Log Level which indicates regularity of the reference curve only.
          NullValue:
            type: boolean
            description: Indicates that there is no measurement within the curve. This attribute is required for the Wellbore DDMS.
          SamplingStart:
            type: number
            title: Sampling Start
            description: The start or smallest value of the ReferenceCurveID, typically the start depth or time of the logging.
          SamplingStop:
            type: number
            title: Sampling Stop
            description: The stop or largest value of the ReferenceCurveID, typically the stop depth or time of the logging.
          DepthUnit:
            type: string
            description: Unit of Measure for TopDepth and BaseDepth.
            pattern: ^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$
          CurveUnit:
            type: string
            description: Unit of Measure for the Log Curve
            pattern: ^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$
          Mnemonic:
            type: string
            description: A short or abbreviated form of the curve name, typically provided by the logging vendor or the processing company.  Curve mnemonics have meaning to expert users.
            examples:
            - PRES_HDRB.BAR
          LogCurveBusinessValueID:
            type: string
            description: The related record id of the Log Curve Business Value Type.
            pattern: ^[\w\-\.]+:reference-data\-\-LogCurveBusinessValue:[\w\-\.\:\%]+:[0-9]*$
          LogCurveMainFamilyID:
            type: string
            description: The related record id of the Log Curve Main Family Type - which is the Geological Physical Quantity measured - such as porosity.
            pattern: ^[\w\-\.]+:reference-data\-\-LogCurveMainFamily:[\w\-\.\:\%]+:[0-9]*$
          LogCurveFamilyID:
            type: string
            description: The related record id of the Log Curve Family - which is the detailed Geological Physical Quantity Measured - such as neutron porosity
            pattern: ^[\w\-\.]+:reference-data\-\-LogCurveFamily:[\w\-\.\:\%]+:[0-9]*$
          NumberOfColumns:
            type: integer
            title: Number Of Columns
            description: The number of columns present in this Curve for a single reference value.  Most curves only have one column per curve.  A single curve may contain an array of columns, and these are commonly present in curves that display as images, for example Borehole Image logs or Variable Density Logs.
            examples:
            - 192
          CurveSampleTypeID:
            type: string
            title: Curve Sample Type ID
            description: The value type to be expected as curve sample values.
            examples:
            - 'namespace:reference-data--CurveSampleType:float:'
            pattern: ^[\w\-\.]+:reference-data\-\-CurveSampleType:[\w\-\.\:\%]+:[0-9]*$
          CurveDescription:
            type: string
            title: Curve Description
            description: Curve description is specific to that single curve mnemonic. In essence, curve description defines the internal factors such as what the curve or measurement ideally is representing, how is it calculated, what are the assumptions and the constants.
            examples:
            - CBL Adjustment Factor, Resistivity Inversion Selection, Detector 1 Barite Constant
      description: ''
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/Curves.
    FrameIdentifier:
      type: string
      title: Frame Identifier
      description: Required for complex DLIS format files defined by having multiple Logical Files and/or multiple Frames.  The Frame Identifier is a numerical attribute that represents the interval spacing of the data within the frame.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/FrameIdentifier
      examples:
      - 2
    LogicalFileIdentifier:
      type: string
      title: Logical File Identifier
      description: Required for complex DLIS format files defined by having multiple Logical Files and/or multiple Frames.  The Logical File Identifier is a numerical attribute that represents the collection of a series of data groups (e.g. logging passes within a single logging run), and each Logical File may contain one or multiple Frames.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/LogicalFileIdentifier
      examples:
      - 3
    SamplingInterval:
      type: number
      title: Sampling Interval
      description: For regularly sampled curves this property holds the sampling interval. For non regular sampled data this property is not set. This property can be captured here for composite log sets and within the Well Log Acquisition schema for raw data for each Log Run using the `LogRun[].SamplingInterval`. The IsRegular flag indicates whether SamplingInterval is required. Unit of measure given by the record's meta[] frame of reference (UOM).
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SamplingInterval
      examples:
      - 0.0254
    ReferenceCurveID:
      type: string
      title: Reference Curve ID
      description: The name of the curve that holds the primary index (reference) values.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/ReferenceCurveID
      examples:
      - MD
    SamplingStart:
      type: number
      title: Sampling Start
      description: The start value/first value of the ReferenceCurveID, typically the smallest value that represents the depth or time of the logging. At Well Log level, this is designed to represent the smallest sampling interval of any and all individual logging runs and passes. Unit of measure given by the record's meta[] frame of reference (UOM).
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SamplingStart
      examples:
      - 2500
    SamplingStop:
      type: number
      title: Sampling Stop
      description: The stop value/last value of the ReferenceCurveID, typically the largest value that represents depth or time of the logging. At the Well Log level, this is designed to represent the largest sampling interval of any and all individual logging runs and passes. Unit of measure given by the record's meta[] frame of reference (UOM).
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SamplingStop
      examples:
      - 7500
    SamplingDomainTypeID:
      type: string
      title: Sampling Domain Type ID
      description: The along wellbore reference value for the Well Log data (e.g. Measured Depth, True Vertical Depth, One-way Travel Time, Calendar Time).
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SamplingDomainTypeID
      examples:
      - 'namespace:reference-data--WellLogSamplingDomainType:Depth:'
      pattern: ^[\w\-\.]+:reference-data\-\-WellLogSamplingDomainType:[\w\-\.\:\%]+:[0-9]*$
    CandidateReferenceCurveIDs:
      type: array
      description: These are candidate reference curves, not real indices, which can be used to create look-up/transformation tables. These candidate reference curves are generally not populated, except in the cases where multiple reference curves are present, e.g. measured depth and time. Supported use cases can be found in WorkedExamples.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/CandidateReferenceCurveIDs
      items:
        type: string
    ZeroTime:
      type: string
      description: Optional time reference for (calendar) time logs. The ISO date time string representing zero time. Not to be confused with seismic travel time zero. The latter is defined by SeismicReferenceDatum.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/ZeroTime
      format: date-time
    SeismicReferenceElevation:
      title: AbstractFacilityVerticalMeasurement
      description: 'Populated only if the WellLog represents time-depth relationships or check shots. It is expressed via the standard AbstractFacilityVerticalMeasurement. The following properties are expected to be present: VerticalMeasurementPathID (typically elevation), VerticalMeasurementTypeID as SeismicReferenceDatum, VerticalMeasurement holding the offset to either the VerticalCRSID or the chained VerticalReferenceID in the parent Wellbore.'
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/SeismicReferenceElevation
      type: object
      properties:
        EffectiveDateTime:
          type: string
          description: The date and time at which a vertical measurement instance becomes effective.
          format: date-time
        VerticalMeasurement:
          type: number
          description: The value of the elevation or depth. Depth is positive downwards from a vertical reference or geodetic datum along a path, which can be vertical; elevation is positive upwards from a geodetic datum along a vertical path. Either can be negative.
        TerminationDateTime:
          type: string
          description: The date and time at which a vertical measurement instance is no longer in effect.
          format: date-time
        VerticalMeasurementTypeID:
          type: string
          description: Specifies the type of vertical measurement (TD, Plugback, Kickoff, Drill Floor, Rotary Table...).
          pattern: ^[\w\-\.]+:reference-data\-\-VerticalMeasurementType:[\w\-\.\:\%]+:[0-9]*$
        VerticalMeasurementPathID:
          type: string
          description: Specifies Measured Depth, True Vertical Depth, or Elevation.
          pattern: ^[\w\-\.]+:reference-data\-\-VerticalMeasurementPath:[\w\-\.\:\%]+:[0-9]*$
        VerticalMeasurementSourceID:
          type: string
          description: Specifies Driller vs Logger.
          pattern: ^[\w\-\.]+:reference-data\-\-VerticalMeasurementSource:[\w\-\.\:\%]+:[0-9]*$
        WellboreTVDTrajectoryID:
          type: string
          description: Specifies what directional survey or wellpath was used to calculate the TVD.
          pattern: ^[\w\-\.]+:work-product-component\-\-WellboreTrajectory:[\w\-\.\:\%]+:[0-9]*$
        VerticalMeasurementUnitOfMeasureID:
          type: string
          description: The unit of measure for the vertical measurement. If a unit of measure and a vertical CRS are provided, the unit of measure provided is taken over the unit of measure from the CRS.
          pattern: ^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$
        VerticalCRSID:
          type: string
          description: A vertical coordinate reference system defines the origin for height or depth values. It is expected that either VerticalCRSID or VerticalReferenceID reference is provided in a given vertical measurement array object, but not both.
          pattern: ^[\w\-\.]+:reference-data\-\-CoordinateReferenceSystem:[\w\-\.\:\%]+:[0-9]*$
        VerticalReferenceID:
          type: string
          description: The reference point from which the relative vertical measurement is made. This is only populated if the measurement has no VerticalCRSID specified. The value entered must match the VerticalMeasurementID for another vertical measurement array element in Wellbore or Well or in a related parent facility. The relationship should be  declared explicitly in VerticalReferenceEntityID. Any chain of measurements must ultimately resolve to a Vertical CRS. It is expected that a VerticalCRSID or a VerticalReferenceID is provided in a given vertical measurement array object, but not both.
        VerticalReferenceEntityID:
          type: string
          description: This relationship identifies the entity (aka record) in which the VerticalReferenceID is found; It could be a different OSDU entity or a self-reference. For example, a Wellbore VerticalMeasurement may reference a member of a VerticalMeasurements[] array in its parent Well record. Alternatively, VerticalReferenceEntityID may be populated with the ID of its own Wellbore record to make explicit that VerticalReferenceID is intended to be found in this record, not another.
          pattern: ^[\w\-\.]+:(master-data\-\-Wellbore|master-data\-\-Well|master-data\-\-Rig):[\w\-\.\:\%]+:[0-9]*$
        VerticalMeasurementDescription:
          type: string
          description: Text which describes a vertical measurement in detail.
    IsRegular:
      type: boolean
      title: Is Regular Flag
      description: Boolean property indicating the sampling mode of the ReferenceCurveID. True means all reference curve values are regularly spaced (see SamplingInterval); false means irregular or discrete sample spacing.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/IsRegular
    WellLogAcquisitionDetails:
      type: object
      title: WellLogAcquisitionDetails
      description: The Well Log Acquisition details object captures Information relevant to the well log acquisition, such as the specific acquisition job, log runs and log passes that this  well log information derives from.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/WellLogAcquisitionDetails
      properties:
        WellLogAcquisitionID:
          type: string
          title: WellLogAcquisitionID
          description: A relationship to the Well Log Acquisition record relevant to this well log and set of log curves.
          pattern: ^[\w\-\.]+:master-data\-\-WellLogAcquisition:[\w\-\.\:\%]+:[0-9]*$
        LogRunIDs:
          type: array
          title: LogRunIDs
          description: |-
            A relationship to particular LogRunIDs specified within the Well Log Acquisition. There can be one or many LogRuns.
            Human readable reference only e.g. no reference value or pattern is available. Data quality rules can be established to assist in managing this relationship.
          items:
            type: string
        LogPassIDs:
          type: array
          title: LogPassIDs
          description: |-
            A relationship to particular LogPassIDs specified within the Well Log Acquisition. There can be one or many LogPasses.
            Human readable reference only e.g. no reference value or pattern is available. Data quality rules can be established to assist in managing this relationship.
          items:
            type: string
    Remarks:
      type: array
      title: Remarks
      description: A remark array for contextual information during the actual log object acquisition. Explains how the measurement in the wellbore is taken on a point in time or depth. Additional information may be included such as bad weather, tool failure, etc. Usually a part of the log header, log remark contains info specific for an acquisition run, specific for a given logging tool (multiple measurements) and/or a specific interval. In essence, log remark represents the external factors and operational environment, directly or indirectly affecting the measurement quality/uncertainty (dynamically over time/depth) - adding both noise and bias to the measurements.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/3/properties/Remarks
      items:
        title: AbstractRemark
        description: A remark object, pairing a remark text with a source, e.g. an author, and a date, which is typically included in an array. The RemarkSequenceNumber acts as unique key in this case.
        type: object
        properties:
          RemarkSequenceNumber:
            type: integer
            title: Remark Sequence Number
            description: A unique identifier for each remark record. This identifier is used to uniquely identify a member in an array of remarks.
            examples:
            - 1
          Remark:
            type: string
            title: Remark
            description: A descriptive comment for this remark.
          RemarkSource:
            type: string
            title: Remark Source
            description: The person, vendor, interpreter or other provider of information.
          RemarkDate:
            type: string
            title: Remark Date
            description: The date the remark was issued.
            format: date
    ExtensionProperties:
      type: object
      description: ''
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/work-product-component/WellLog.1.5.0.json#/properties/data/allOf/4/properties/ExtensionProperties.
    location:
      type: object
      description: 'Geojson reference to the item. Not an OSDU attribute (Smart Data Models addition): the GeoJSON geometry of the first feature of the OSDU WGS 84 coordinates (SpatialPoint (or SpatialArea).Wgs84Coordinates), copied so that NGSI-LD geo-queries work. The OSDU structure is kept unchanged in SpatialPoint (or SpatialArea).'
      x-ngsi:
        type: GeoProperty
      properties:
        type:
          type: string
          enum:
          - Point
          - LineString
          - Polygon
          - MultiPoint
          - MultiLineString
          - MultiPolygon
        coordinates:
          type: array
      required:
      - type
      - coordinates
  type: object
  description: A well log is a data type that correlates a particular measurement or multiple measurements in a wellbore against depth and/or time within that wellbore. When plotted visually, well logs are typically long line graphs (called curves) but may sometimes be discrete points or intervals. This schema object is intended for digital well logs, not raster log files or raster calibration files, but may be used for the latter in the absence of a defined OSDU schema for these use cases. (OSDU kind osdu:wks:work-product-component--WellLog:1.5.0, OSDU Data Definitions v0.30.1. The attributes of the record's `data` block are entity attributes, with their OSDU names verbatim; the record envelope keeps osduId (OSDU `id`), kind, tags, ancestry, meta and legal; acl, version and the system audit fields are left out. OSDU abstract schemas used by nested attributes are in $defs.)
  required:
  - id
  - type
  - kind
  x-version: 0.0.1
  x-model-tags: OSDU,OpenGroup,OilAndGas,Subsurface,WellLog,Petrophysics,WorkProductComponent
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/osdu-data-definitions/models/WellLog/schema.json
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

#### WellLog NGSI-v2 key-values Example

Here is an example of a WellLog in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WellLog:osdu:1013_akm11_1978_comp",
  "type": "WellLog",
  "osduId": "osdu:work-product-component--WellLog:1013_akm11_1978_comp",
  "kind": "osdu:wks:work-product-component--WellLog:1.5.0",
  "ResourceSecurityClassification": "osdu:reference-data--ResourceSecurityClassification:RESTRICTED:",
  "Name": "1013_akm11_1978_comp.las",
  "Description": "Well Log",
  "Datasets": [
    "osdu:dataset--File.Generic:1013_akm11_1978_comp.las:"
  ],
  "WellboreID": "urn:ngsi-ld:Wellbore:osdu:1013",
  "Curves": [
    {
      "Mnemonic": "DEPT",
      "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
      "CurveUnit": "osdu:reference-data--UnitOfMeasure:M:",
      "SamplingStart": 2182.0,
      "SamplingStop": 2481.0
    },
    {
      "Mnemonic": "GR",
      "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
      "CurveUnit": "osdu:reference-data--UnitOfMeasure:GAPI:",
      "SamplingStart": 2182.0,
      "SamplingStop": 2481.0
    },
    {
      "Mnemonic": "DT",
      "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
      "CurveUnit": "osdu:reference-data--UnitOfMeasure:US%2FF:",
      "SamplingStart": 2182.0,
      "SamplingStop": 2481.0
    },
    {
      "Mnemonic": "RHOB",
      "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
      "CurveUnit": "osdu:reference-data--UnitOfMeasure:G%2FC3:",
      "SamplingStart": 2182.0,
      "SamplingStop": 2481.0
    },
    {
      "Mnemonic": "DRHO",
      "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
      "CurveUnit": "osdu:reference-data--UnitOfMeasure:G%2FC3:",
      "SamplingStart": 2182.0,
      "SamplingStop": 2481.0
    },
    {
      "Mnemonic": "NPHI",
      "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
      "CurveUnit": "osdu:reference-data--UnitOfMeasure:V%2FV:",
      "SamplingStart": 2182.0,
      "SamplingStop": 2481.0
    }
  ],
  "SamplingStart": 2182.0004,
  "SamplingStop": 2481.0,
  "ReferenceCurveID": "DEPT",
  "source": "Real open data: TNO / NLOG (Netherlands Oil and Gas portal, www.nlog.nl; NLOG claims no rights on the information and allows copying and redistribution) as prepared by OSDU in the open-test-data repository, rc--3.0.0/4-instances/TNO (Apache-2.0, https://community.opengroup.org/osdu/data/open-test-data). Record well logs/load_log_1.0.0_1013_akm11_1978_comp_las.json (schema osdu:wks:work-product-component--WellLog:1.0.0) mapped to osdu:wks:work-product-component--WellLog:1.5.0 by the Smart Data Models translator: record id osdu:work-product-component--WellLog:1013_akm11_1978_comp assigned here (the manifest only has a surrogate key; OSDU assigns the id at ingestion); Datasets surrogate key replaced by the id of the dataset--File.Generic record of 1013_akm11_1978_comp.las; deprecated TopMeasuredDepth/BottomMeasuredDepth and Curves[].TopDepth/BaseDepth moved to SamplingStart/SamplingStop as the schema instructs; ReferenceCurveID set to the DEPT index curve; record kind set to the current schema version."
}
```

</details>

#### WellLog NGSI-v2 normalized Example

Here is an example of a WellLog in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WellLog:osdu:1013_akm11_1978_comp",
  "type": "WellLog",
  "osduId": {
    "type": "Text",
    "value": "osdu:work-product-component--WellLog:1013_akm11_1978_comp"
  },
  "kind": {
    "type": "Text",
    "value": "osdu:wks:work-product-component--WellLog:1.5.0"
  },
  "ResourceSecurityClassification": {
    "type": "Text",
    "value": "osdu:reference-data--ResourceSecurityClassification:RESTRICTED:"
  },
  "Name": {
    "type": "Text",
    "value": "1013_akm11_1978_comp.las"
  },
  "Description": {
    "type": "Text",
    "value": "Well Log"
  },
  "Datasets": {
    "type": "StructuredValue",
    "value": [
      "osdu:dataset--File.Generic:1013_akm11_1978_comp.las:"
    ]
  },
  "WellboreID": {
    "type": "URL",
    "value": "urn:ngsi-ld:Wellbore:osdu:1013"
  },
  "Curves": {
    "type": "StructuredValue",
    "value": [
      {
        "Mnemonic": "DEPT",
        "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
        "CurveUnit": "osdu:reference-data--UnitOfMeasure:M:",
        "SamplingStart": 2182.0,
        "SamplingStop": 2481.0
      },
      {
        "Mnemonic": "GR",
        "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
        "CurveUnit": "osdu:reference-data--UnitOfMeasure:GAPI:",
        "SamplingStart": 2182.0,
        "SamplingStop": 2481.0
      },
      {
        "Mnemonic": "DT",
        "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
        "CurveUnit": "osdu:reference-data--UnitOfMeasure:US%2FF:",
        "SamplingStart": 2182.0,
        "SamplingStop": 2481.0
      },
      {
        "Mnemonic": "RHOB",
        "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
        "CurveUnit": "osdu:reference-data--UnitOfMeasure:G%2FC3:",
        "SamplingStart": 2182.0,
        "SamplingStop": 2481.0
      },
      {
        "Mnemonic": "DRHO",
        "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
        "CurveUnit": "osdu:reference-data--UnitOfMeasure:G%2FC3:",
        "SamplingStart": 2182.0,
        "SamplingStop": 2481.0
      },
      {
        "Mnemonic": "NPHI",
        "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
        "CurveUnit": "osdu:reference-data--UnitOfMeasure:V%2FV:",
        "SamplingStart": 2182.0,
        "SamplingStop": 2481.0
      }
    ]
  },
  "SamplingStart": {
    "type": "Number",
    "value": 2182.0004
  },
  "SamplingStop": {
    "type": "Number",
    "value": 2481.0
  },
  "ReferenceCurveID": {
    "type": "Text",
    "value": "DEPT"
  },
  "source": {
    "type": "Text",
    "value": "Real open data: TNO / NLOG (Netherlands Oil and Gas portal, www.nlog.nl; NLOG claims no rights on the information and allows copying and redistribution) as prepared by OSDU in the open-test-data repository, rc--3.0.0/4-instances/TNO (Apache-2.0, https://community.opengroup.org/osdu/data/open-test-data). Record well logs/load_log_1.0.0_1013_akm11_1978_comp_las.json (schema osdu:wks:work-product-component--WellLog:1.0.0) mapped to osdu:wks:work-product-component--WellLog:1.5.0 by the Smart Data Models translator: record id osdu:work-product-component--WellLog:1013_akm11_1978_comp assigned here (the manifest only has a surrogate key; OSDU assigns the id at ingestion); Datasets surrogate key replaced by the id of the dataset--File.Generic record of 1013_akm11_1978_comp.las; deprecated TopMeasuredDepth/BottomMeasuredDepth and Curves[].TopDepth/BaseDepth moved to SamplingStart/SamplingStop as the schema instructs; ReferenceCurveID set to the DEPT index curve; record kind set to the current schema version."
  }
}
```

</details>

#### WellLog NGSI-LD key-values Example

Here is an example of a WellLog in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WellLog:osdu:1013_akm11_1978_comp",
  "type": "WellLog",
  "osduId": "osdu:work-product-component--WellLog:1013_akm11_1978_comp",
  "kind": "osdu:wks:work-product-component--WellLog:1.5.0",
  "ResourceSecurityClassification": "osdu:reference-data--ResourceSecurityClassification:RESTRICTED:",
  "Name": "1013_akm11_1978_comp.las",
  "Description": "Well Log",
  "Datasets": [
    "osdu:dataset--File.Generic:1013_akm11_1978_comp.las:"
  ],
  "WellboreID": "urn:ngsi-ld:Wellbore:osdu:1013",
  "Curves": [
    {
      "Mnemonic": "DEPT",
      "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
      "CurveUnit": "osdu:reference-data--UnitOfMeasure:M:",
      "SamplingStart": 2182.0,
      "SamplingStop": 2481.0
    },
    {
      "Mnemonic": "GR",
      "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
      "CurveUnit": "osdu:reference-data--UnitOfMeasure:GAPI:",
      "SamplingStart": 2182.0,
      "SamplingStop": 2481.0
    },
    {
      "Mnemonic": "DT",
      "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
      "CurveUnit": "osdu:reference-data--UnitOfMeasure:US%2FF:",
      "SamplingStart": 2182.0,
      "SamplingStop": 2481.0
    },
    {
      "Mnemonic": "RHOB",
      "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
      "CurveUnit": "osdu:reference-data--UnitOfMeasure:G%2FC3:",
      "SamplingStart": 2182.0,
      "SamplingStop": 2481.0
    },
    {
      "Mnemonic": "DRHO",
      "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
      "CurveUnit": "osdu:reference-data--UnitOfMeasure:G%2FC3:",
      "SamplingStart": 2182.0,
      "SamplingStop": 2481.0
    },
    {
      "Mnemonic": "NPHI",
      "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
      "CurveUnit": "osdu:reference-data--UnitOfMeasure:V%2FV:",
      "SamplingStart": 2182.0,
      "SamplingStop": 2481.0
    }
  ],
  "SamplingStart": 2182.0004,
  "SamplingStop": 2481.0,
  "ReferenceCurveID": "DEPT",
  "source": "Real open data: TNO / NLOG (Netherlands Oil and Gas portal, www.nlog.nl; NLOG claims no rights on the information and allows copying and redistribution) as prepared by OSDU in the open-test-data repository, rc--3.0.0/4-instances/TNO (Apache-2.0, https://community.opengroup.org/osdu/data/open-test-data). Record well logs/load_log_1.0.0_1013_akm11_1978_comp_las.json (schema osdu:wks:work-product-component--WellLog:1.0.0) mapped to osdu:wks:work-product-component--WellLog:1.5.0 by the Smart Data Models translator: record id osdu:work-product-component--WellLog:1013_akm11_1978_comp assigned here (the manifest only has a surrogate key; OSDU assigns the id at ingestion); Datasets surrogate key replaced by the id of the dataset--File.Generic record of 1013_akm11_1978_comp.las; deprecated TopMeasuredDepth/BottomMeasuredDepth and Curves[].TopDepth/BaseDepth moved to SamplingStart/SamplingStop as the schema instructs; ReferenceCurveID set to the DEPT index curve; record kind set to the current schema version.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/osdu-data-definitions/models/WellLog/context.jsonld"
  ]
}
```

</details>

#### WellLog NGSI-LD normalized Example

Here is an example of a WellLog in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:WellLog:osdu:1013_akm11_1978_comp",
  "type": "WellLog",
  "osduId": {
    "type": "Property",
    "value": "osdu:work-product-component--WellLog:1013_akm11_1978_comp"
  },
  "kind": {
    "type": "Property",
    "value": "osdu:wks:work-product-component--WellLog:1.5.0"
  },
  "ResourceSecurityClassification": {
    "type": "Property",
    "value": "osdu:reference-data--ResourceSecurityClassification:RESTRICTED:"
  },
  "Name": {
    "type": "Property",
    "value": "1013_akm11_1978_comp.las"
  },
  "Description": {
    "type": "Property",
    "value": "Well Log"
  },
  "Datasets": {
    "type": "Property",
    "value": [
      "osdu:dataset--File.Generic:1013_akm11_1978_comp.las:"
    ]
  },
  "WellboreID": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Wellbore:osdu:1013"
  },
  "Curves": {
    "type": "Property",
    "value": [
      {
        "Mnemonic": "DEPT",
        "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
        "CurveUnit": "osdu:reference-data--UnitOfMeasure:M:",
        "SamplingStart": 2182.0,
        "SamplingStop": 2481.0
      },
      {
        "Mnemonic": "GR",
        "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
        "CurveUnit": "osdu:reference-data--UnitOfMeasure:GAPI:",
        "SamplingStart": 2182.0,
        "SamplingStop": 2481.0
      },
      {
        "Mnemonic": "DT",
        "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
        "CurveUnit": "osdu:reference-data--UnitOfMeasure:US%2FF:",
        "SamplingStart": 2182.0,
        "SamplingStop": 2481.0
      },
      {
        "Mnemonic": "RHOB",
        "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
        "CurveUnit": "osdu:reference-data--UnitOfMeasure:G%2FC3:",
        "SamplingStart": 2182.0,
        "SamplingStop": 2481.0
      },
      {
        "Mnemonic": "DRHO",
        "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
        "CurveUnit": "osdu:reference-data--UnitOfMeasure:G%2FC3:",
        "SamplingStart": 2182.0,
        "SamplingStop": 2481.0
      },
      {
        "Mnemonic": "NPHI",
        "DepthUnit": "osdu:reference-data--UnitOfMeasure:M:",
        "CurveUnit": "osdu:reference-data--UnitOfMeasure:V%2FV:",
        "SamplingStart": 2182.0,
        "SamplingStop": 2481.0
      }
    ]
  },
  "SamplingStart": {
    "type": "Property",
    "value": 2182.0004
  },
  "SamplingStop": {
    "type": "Property",
    "value": 2481.0
  },
  "ReferenceCurveID": {
    "type": "Property",
    "value": "DEPT"
  },
  "source": {
    "type": "Property",
    "value": "Real open data: TNO / NLOG (Netherlands Oil and Gas portal, www.nlog.nl; NLOG claims no rights on the information and allows copying and redistribution) as prepared by OSDU in the open-test-data repository, rc--3.0.0/4-instances/TNO (Apache-2.0, https://community.opengroup.org/osdu/data/open-test-data). Record well logs/load_log_1.0.0_1013_akm11_1978_comp_las.json (schema osdu:wks:work-product-component--WellLog:1.0.0) mapped to osdu:wks:work-product-component--WellLog:1.5.0 by the Smart Data Models translator: record id osdu:work-product-component--WellLog:1013_akm11_1978_comp assigned here (the manifest only has a surrogate key; OSDU assigns the id at ingestion); Datasets surrogate key replaced by the id of the dataset--File.Generic record of 1013_akm11_1978_comp.las; deprecated TopMeasuredDepth/BottomMeasuredDepth and Curves[].TopDepth/BaseDepth moved to SamplingStart/SamplingStop as the schema instructs; ReferenceCurveID set to the DEPT index curve; record kind set to the current schema version."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/osdu-data-definitions/models/WellLog/context.jsonld"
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
