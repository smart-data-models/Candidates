<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: Wellbore
================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/Apache-2.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A hole in the ground extending from a point at the earth's surface to the maximum point of penetration. (OSDU kind osdu:wks:master-data--Wellbore:1.5.1, OSDU Data Definitions v0.30.1. The attributes of the record's `data` block are entity attributes, with their OSDU names verbatim; the record envelope keeps osduId (OSDU `id`), kind, tags, ancestry, meta and legal; acl, version and the system audit fields are left out. OSDU abstract schemas used by nested attributes are in $defs.)**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity: urn:ngsi-ld:Wellbore:&lt;namespace&gt;:&lt;code&gt;, built from the OSDU record id &lt;namespace&gt;:master-data--Wellbore:&lt;code&gt; (kept in osduId).
- `type[string]`: NGSI-LD Entity type. It must be equal to 'Wellbore'
- `dateCreated[date-time]`: Entity creation timestamp. It may correspond to the OSDU system property createTime. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. It may correspond to the OSDU system property modifyTime. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data (not to be confused with the OSDU attribute `Source`).
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `osduId[string]`: OSDU record id (renamed from `id`, an NGSI-LD reserved term). Previously called ResourceID or SRN which identifies this OSDU resource object without version. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/id](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/id)
- `kind[string]`: The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/. For this model: osdu:wks:master-data--Wellbore:1.5.1 (or another version of the same kind). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/kind](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/kind)
- `tags[object]`: A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/tags](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/tags)
- `ancestry[object]`: The links to data, which constitute the inputs, from which this record instance is derived. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/ancestry](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/ancestry)
  - `parents[array]`: An array of none, one or many entity references of 'direct parents' in the data platform, which mark the current record as a derivative. In contrast to other relationships, the source record version is required. During record creation or update the ancestry.parents[] relationships are used to collect the legal tags from the sources and aggregate them in the legal.legaltags[] array. As a consequence, should e.g., one or more of the legal tags of the source data expire, the access to the derivatives is also terminated. For details, see ComplianceService tutorial, 'Creating derivative Records'.
- `meta[array]`: The Frame of Reference meta data section linking the named properties to self-contained definitions. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/meta](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/meta)
- `legal[object]`: The entity's legal tags and compliance status. The actual contents associated with the legal tags is managed by the Compliance Service. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/legal](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/legal)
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
- `NameAliases[array]`: Alternative names, including historical, by which this master data is/has been known (it should include all the identifiers). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/NameAliases](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/NameAliases)
- `GeoContexts[array]`: List of geographic entities which provide context to the master data. This may include multiple types or multiple values of the same type. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/GeoContexts](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/GeoContexts)
- `SpatialLocation[object]`: The spatial location information such as coordinates, CRS information (left empty when not appropriate). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/SpatialLocation](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/SpatialLocation)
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
- `VersionCreationReason[string]`: This describes the reason that caused the creation of a new version of this master data. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/VersionCreationReason](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/VersionCreationReason)
- `TechnicalAssurances[array]`: Describes a record's overall suitability for general business consumption in context of one or more workflows/personas based on data quality and reviewer's decisions. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single preferred or definitive record by comparison with other records. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/TechnicalAssurances](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/TechnicalAssurances)
- `FacilityID[string]`: Native identifier from a Master Data Management System or other trusted source external to OSDU - stored here in order to allow for multi-system connection and synchronization. If used, the Source property should identify that source system. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityID)
- `FacilityTypeID[string]`: The definition of a kind of capability to perform a business function or a service. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityTypeID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityTypeID)
- `FacilityOperators[array]`: The history of operator organizations of the facility. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityOperators](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityOperators)
- `InitialOperatorID[uri]`: A initial operator organization ID; the organization ID may also be found in the FacilityOperatorOrganisationID of the FacilityOperator array providing the actual dates. In OSDU this is a record id matching ^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$; here it is the NGSI-LD id of the Organisation entity (urn:ngsi-ld:Organisation:&lt;namespace&gt;:&lt;code&gt;). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/InitialOperatorID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/InitialOperatorID)
- `CurrentOperatorID[uri]`: The current operator organization ID; the organization ID may also be found in the FacilityOperatorOrganisationID of the FacilityOperator array providing the actual dates. In OSDU this is a record id matching ^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$; here it is the NGSI-LD id of the Organisation entity (urn:ngsi-ld:Organisation:&lt;namespace&gt;:&lt;code&gt;). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/CurrentOperatorID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/CurrentOperatorID)
- `DataSourceOrganisationID[uri]`: The main source of the header information. In OSDU this is a record id matching ^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$; here it is the NGSI-LD id of the Organisation entity (urn:ngsi-ld:Organisation:&lt;namespace&gt;:&lt;code&gt;). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/DataSourceOrganisationID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/DataSourceOrganisationID)
- `OperatingEnvironmentID[string]`: Identifies the Facility's general location as being onshore vs. offshore. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/OperatingEnvironmentID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/OperatingEnvironmentID)
- `FacilityName[string]`: Name of the Facility. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityName](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityName)
- `FacilityDescription[string]`: A descriptive text or remark about the Facility. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityDescription](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityDescription)
- `FacilityStates[array]`: The history of life cycle states the facility has been through. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityStates](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityStates)
- `FacilityEvents[array]`: A list of key facility events. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityEvents](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityEvents)
- `FacilitySpecifications[array]`: facilitySpecification maintains the specification like slot name, wellbore drilling permit number, rig name etc. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilitySpecifications](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilitySpecifications)
- `WellID[uri]`: In OSDU this is a record id matching ^[\w\-\.]+:master-data\-\-Well:[\w\-\.\:\%]+:[0-9]*$; here it is the NGSI-LD id of the Well entity (urn:ngsi-ld:Well:&lt;namespace&gt;:&lt;code&gt;). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WellID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WellID)
- `SequenceNumber[integer]`: A number that indicates the order in which wellbores were drilled. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/SequenceNumber](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/SequenceNumber)
- `VerticalMeasurements[array]`: List of all depths and elevations pertaining to the wellbore, like, plug back measured depth, total measured depth, KB elevation. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/VerticalMeasurements](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/VerticalMeasurements)
- `DrillingReasons[array]`: The history of drilling reasons of the wellbore. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/DrillingReasons](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/DrillingReasons)
- `WellboreReasonID[string]`: The relationship to a reference-data record explaining the reason why this wellbore was drilled. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WellboreReasonID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WellboreReasonID)
- `KickOffWellbore[uri]`: This is a pointer to the parent wellbore. The wellbore that starts from top has no parent. In OSDU this is a record id matching ^[\w\-\.]+:master-data\-\-Wellbore:[\w\-\.\:\%]+:[0-9]*$; here it is the NGSI-LD id of the Wellbore entity (urn:ngsi-ld:Wellbore:&lt;namespace&gt;:&lt;code&gt;). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/KickOffWellbore](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/KickOffWellbore)
- `TrajectoryTypeID[string]`: Profile Type [Wellbore Trajectory Type] is the general geometry of the wellbore relative to the vertical plane. The specific criteria for Profile Type may vary by operator or regulator. The facet value may change if conditions encountered during drilling are not what was planned or permitted. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/TrajectoryTypeID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/TrajectoryTypeID)
- `DefinitiveTrajectoryID[uri]`: SRN of Wellbore Trajectory which is considered the authoritative or preferred version. In OSDU this is a record id matching ^[\w\-\.]+:work-product-component\-\-WellboreTrajectory:[\w\-\.\:\%]+:[0-9]*$; here it is the NGSI-LD id of the WellboreTrajectory entity (urn:ngsi-ld:WellboreTrajectory:&lt;namespace&gt;:&lt;code&gt;). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/DefinitiveTrajectoryID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/DefinitiveTrajectoryID)
- `TargetFormation[string]`: The Formation of interest for which the Wellbore is drilled to interact with. The Wellbore may terminate in a lower formation if the requirement is to drill through the entirety of the target formation, therefore this is not necessarily the Formation at TD. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/TargetFormation](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/TargetFormation)
- `FormationNameAtTotalDepth[string]`: The name of the formation encountered at total depth. The value is not controlled by any reference value list. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/FormationNameAtTotalDepth](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/FormationNameAtTotalDepth)
- `DefaultVerticalMeasurementID[string]`: The default datum reference point, or zero depth point, used to determine other points vertically in a wellbore. References an entry in the Vertical Measurements array of this wellbore. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/DefaultVerticalMeasurementID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/DefaultVerticalMeasurementID)
- `ProjectedBottomHoleLocation[object]`: The bottom hole location of the wellbore denoted by a projected horizontal coordinate reference system (Horizontal CRS), such a UTM zone. 'Projected' in this property does not mean 'planned' or 'projected-to-bit'. If both GeographicBottomHoleLocation and ProjectedBottomHoleLocation properties are populated on this wellbore, they must identify the same point, just in different CRSs. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/ProjectedBottomHoleLocation](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/ProjectedBottomHoleLocation)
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
- `GeographicBottomHoleLocation[object]`: The bottom hole location of the wellbore denoted by a specified geographic horizontal coordinate reference system (Horizontal CRS), such as WGS84, NAD27, or ED50. If both GeographicBottomHoleLocation and ProjectedBottomHoleLocation properties are populated on this wellbore, they must identify the same point, just in different CRSs. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/GeographicBottomHoleLocation](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/GeographicBottomHoleLocation)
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
- `BusinessIntentionID[string]`: Business Intention [Well Business Intention] is the general purpose for which resources are approved for drilling a new well or subsequent wellbore(s). Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/BusinessIntentionID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/BusinessIntentionID)
- `RoleID[string]`: Role [Well Role] is the current purpose, whether planned or actual. If there are multiple Roles among a wellbore's components, the well may be assigned the facet value with the highest significance. The value of Role may change over the Life Cycle. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/RoleID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/RoleID)
- `InterestTypeID[string]`: Business Interest [Well Interest Type] describes whether a company currently considers a wellbore entity or its data to be a real or planned asset, and if so, the nature of and motivation for that company's interest. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/InterestTypeID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/InterestTypeID)
- `HistoricalInterests[array]`: The list of past and present interests associated with the time period they were/are valid. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/HistoricalInterests](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/HistoricalInterests)
- `WasBusinessInterestFinancialOperated[boolean]`: Identifies, for the purpose of current use, if the Business Interest [Well Interest Type] for this Well has ever been FinancialOperated in the past. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WasBusinessInterestFinancialOperated](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WasBusinessInterestFinancialOperated)
- `WasBusinessInterestFinancialNonOperated[boolean]`: Identifies, for the purpose of current use, if the Business Interest [Well Interest Type] for this Well has ever been FinancialNonOperated in the past. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WasBusinessInterestFinancialNonOperated](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WasBusinessInterestFinancialNonOperated)
- `WasBusinessInterestObligatory[boolean]`: Identifies, for the purpose of current use, if the Business Interest [Well Interest Type] for this Well has ever been Obligatory in the past. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WasBusinessInterestObligatory](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WasBusinessInterestObligatory)
- `WasBusinessInterestTechnical[boolean]`: Identifies, for the purpose of current use, if the Business Interest [Well Interest Type] for this Well has ever been Technical in the past. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WasBusinessInterestTechnical](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WasBusinessInterestTechnical)
- `PrimaryProductTypeID[string]`: Product Type [Well Product Type] is the physical product(s) that can be attributed to any wellbore component. A Primary Product Significance identifies the Product Type that is most significant. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/PrimaryProductTypeID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/PrimaryProductTypeID)
- `SecondaryProductTypeID[string]`: Product Type [Well Product Type] is the physical product(s) that can be attributed to any wellbore component. A Secondary Product Significance identifies the Product Type that is the second most significant. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/SecondaryProductTypeID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/SecondaryProductTypeID)
- `TertiaryProductTypeID[string]`: Product Type [Well Product Type] is the physical product(s) that can be attributed to any wellbore component. A Tertiary Product Significance identifies the Product Type that is the third most significant. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/TertiaryProductTypeID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/TertiaryProductTypeID)
- `ShowProductTypeID[string]`: Product Type [Well Product Type] is the physical product(s) that can be attributed to any wellbore component. A Show Product Significance identifies a Product Type present in non-commercial quantity. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/ShowProductTypeID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/ShowProductTypeID)
- `ConditionID[string]`: Condition [Well Condition] is the operational state of a wellbore component relative to the Role [Well Role]. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/ConditionID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/ConditionID)
- `FluidDirectionID[string]`: Fluid Direction [Well Fluid Direction] is the flow direction of the wellhead stream. The facet value can change over the life of the wellbore. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/FluidDirectionID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/FluidDirectionID)
- `OutcomeID[string]`: Outcome [Well Drilling Outcome] is the result of attempting to accomplish the Business Intention [Well Business Intention]. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/OutcomeID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/OutcomeID)
- `StatusSummaryID[string]`: Identifies the status of a wellbore component in a way that may combine and-or summarize concepts found in other status facets. For example, a Wellbore Status Summary of Gas Injector Shut-in, which contains commonly desired business information, combines concepts from Product Type, Fluid Direction, and Condition. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/StatusSummaryID](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/StatusSummaryID)
- `WellboreCosts[array]`: The array of WellActivityPhaseType and associated Cost values. Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WellboreCosts](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WellboreCosts)
- `ExtensionProperties[object]`: . Model: [https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/4/properties/ExtensionProperties.](https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/4/properties/ExtensionProperties.)
- `location[object]`: Geojson reference to the item. Not an OSDU attribute (Smart Data Models addition): the GeoJSON geometry of the first feature of the OSDU WGS 84 coordinates (SpatialLocation.Wgs84Coordinates), copied so that NGSI-LD geo-queries work. The OSDU structure is kept unchanged in SpatialLocation.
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
Wellbore:
  properties:
    id:
      type: string
      format: uri
      description: 'Unique identifier of the entity: urn:ngsi-ld:Wellbore:<namespace>:<code>, built from the OSDU record id <namespace>:master-data--Wellbore:<code> (kept in osduId).'
      x-ngsi:
        type: Property
    type:
      type: string
      enum:
      - Wellbore
      description: NGSI-LD Entity type. It must be equal to 'Wellbore'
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
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/id
      title: Entity ID
      type: string
      pattern: ^[\w\-\.]+:master-data\-\-Wellbore:[\w\-\.\:\%]+$
      examples:
      - namespace:master-data--Wellbore:c7c421a7-f496-5aef-8093-298c32bfdea9
    kind:
      description: 'The schema identification for the OSDU resource object following the pattern {Namespace}:{Source}:{Type}:{VersionMajor}.{VersionMinor}.{VersionPatch}. The versioning scheme follows the semantic versioning, https://semver.org/. For this model: osdu:wks:master-data--Wellbore:1.5.1 (or another version of the same kind).'
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/kind
      title: Entity Kind
      type: string
      pattern: ^[\w\-\.]+:[\w\-\.]+:[\w\-\.]+:[0-9]+.[0-9]+.[0-9]+$
      examples:
      - osdu:wks:master-data--Wellbore:1.5.1
    tags:
      title: Tag Dictionary
      description: A generic dictionary of string keys mapping to string value. Only strings are permitted as keys and values.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/tags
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
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/ancestry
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
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/meta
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
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/legal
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
    NameAliases:
      type: array
      description: Alternative names, including historical, by which this master data is/has been known (it should include all the identifiers).
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/NameAliases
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
    GeoContexts:
      type: array
      description: List of geographic entities which provide context to the master data. This may include multiple types or multiple values of the same type.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/GeoContexts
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
    SpatialLocation:
      title: AbstractSpatialLocation
      description: The spatial location information such as coordinates, CRS information (left empty when not appropriate).
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/SpatialLocation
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
    VersionCreationReason:
      type: string
      description: This describes the reason that caused the creation of a new version of this master data.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/VersionCreationReason
    TechnicalAssurances:
      type: array
      title: Technical Assurances
      description: 'Describes a record''s overall suitability for general business consumption in context of one or more workflows/personas based on data quality and reviewer''s decisions. Clarifications: Since Certified is the highest classification of suitable quality, any further change or versioning of a Certified record should be carefully considered and justified. If a Technical Assurance value is not populated then one can assume the data has not been evaluated or its quality is unknown (=Unevaluated). Technical Assurance values are not intended to be used for the identification of a single preferred or definitive record by comparison with other records.'
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractMaster.1.2.0.json#/properties/TechnicalAssurances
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
    FacilityID:
      type: string
      title: External Facility Identifier
      description: Native identifier from a Master Data Management System or other trusted source external to OSDU - stored here in order to allow for multi-system connection and synchronization. If used, the Source property should identify that source system.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityID
    FacilityTypeID:
      type: string
      description: The definition of a kind of capability to perform a business function or a service.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityTypeID
      pattern: ^[\w\-\.]+:reference-data\-\-FacilityType:[\w\-\.\:\%]+:[0-9]*$
    FacilityOperators:
      type: array
      description: The history of operator organizations of the facility.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityOperators
      items:
        title: AbstractFacilityOperator
        description: The organisation that was responsible for a facility at some point in time.
        type: object
        properties:
          FacilityOperatorID:
            type: string
            title: Facility Operator ID
            description: Internal, unique identifier for an item 'AbstractFacilityOperator'. This identifier is used by 'AbstractFacility.CurrentOperatorID' and 'AbstractFacility.InitialOperatorID'.
          FacilityOperatorOrganisationID:
            type: string
            description: The company that currently operates, or previously operated the facility
            pattern: ^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$
          EffectiveDateTime:
            type: string
            description: The date and time at which the facility operator becomes effective.
            format: date-time
          TerminationDateTime:
            type: string
            description: The date and time at which the facility operator is no longer in effect. If the operator is still effective, the 'TerminationDateTime' is left absent.
            format: date-time
          Remark:
            type: string
            description: A comment or remark about the facility operator.
    InitialOperatorID:
      type: string
      format: uri
      description: A initial operator organization ID; the organization ID may also be found in the FacilityOperatorOrganisationID of the FacilityOperator array providing the actual dates. In OSDU this is a record id matching ^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$; here it is the NGSI-LD id of the Organisation entity (urn:ngsi-ld:Organisation:<namespace>:<code>).
      x-ngsi:
        type: Relationship
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/InitialOperatorID
    CurrentOperatorID:
      type: string
      format: uri
      description: The current operator organization ID; the organization ID may also be found in the FacilityOperatorOrganisationID of the FacilityOperator array providing the actual dates. In OSDU this is a record id matching ^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$; here it is the NGSI-LD id of the Organisation entity (urn:ngsi-ld:Organisation:<namespace>:<code>).
      x-ngsi:
        type: Relationship
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/CurrentOperatorID
    DataSourceOrganisationID:
      type: string
      format: uri
      description: The main source of the header information. In OSDU this is a record id matching ^[\w\-\.]+:master-data\-\-Organisation:[\w\-\.\:\%]+:[0-9]*$; here it is the NGSI-LD id of the Organisation entity (urn:ngsi-ld:Organisation:<namespace>:<code>).
      x-ngsi:
        type: Relationship
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/DataSourceOrganisationID
    OperatingEnvironmentID:
      type: string
      description: Identifies the Facility's general location as being onshore vs. offshore.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/OperatingEnvironmentID
      pattern: ^[\w\-\.]+:reference-data\-\-OperatingEnvironment:[\w\-\.\:\%]+:[0-9]*$
    FacilityName:
      type: string
      description: Name of the Facility.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityName
    FacilityDescription:
      type: string
      title: Facility Description
      description: A descriptive text or remark about the Facility.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityDescription
    FacilityStates:
      type: array
      description: The history of life cycle states the facility has been through.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityStates
      items:
        title: AbstractFacilityState
        description: The life cycle status of a facility at some point in time.
        type: object
        properties:
          EffectiveDateTime:
            type: string
            description: The date and time at which the facility state becomes effective.
            format: date-time
          TerminationDateTime:
            type: string
            description: The date and time at which the facility state is no longer in effect.
            format: date-time
          FacilityStateTypeID:
            type: string
            description: Life Cycle [Facility State Type] is a set of major phases that are significant to regulators and/or business stakeholders. Life Cycle may apply to a well or its components [or other facility].
            pattern: ^[\w\-\.]+:reference-data\-\-FacilityStateType:[\w\-\.\:\%]+:[0-9]*$
          Remark:
            type: string
            description: A comment or remark about the facility state.
    FacilityEvents:
      type: array
      description: A list of key facility events.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilityEvents
      items:
        title: AbstractFacilityEvent
        description: A significant occurrence in the life of a facility, which often changes its state, or the state of one of its components. It can describe a point-in-time (event) or a time interval of a specific type (FacilityEventType).
        type: object
        properties:
          FacilityEventTypeID:
            type: string
            description: 'The facility event type is a picklist. Examples: ''Permit'', ''Spud'', ''Abandon'', etc.'
            pattern: ^[\w\-\.]+:reference-data\-\-FacilityEventType:[\w\-\.\:\%]+:[0-9]*$
          EffectiveDateTime:
            type: string
            description: The date and time at which the event took place or takes effect.
            format: date-time
          TerminationDateTime:
            type: string
            description: The date and time at which the event is no longer in effect. For point-in-time events the 'TerminationDateTime' must be set equal to 'EffectiveDateTime'. Open time intervals have an absent 'TerminationDateTime'.
            format: date-time
          Remark:
            type: string
            description: A comment or remark about the facility event.
    FacilitySpecifications:
      type: array
      description: facilitySpecification maintains the specification like slot name, wellbore drilling permit number, rig name etc.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/abstract/AbstractFacility.1.1.0.json#/properties/FacilitySpecifications
      items:
        title: AbstractFacilitySpecification
        description: A property, characteristic, or attribute about a facility that is not described explicitly elsewhere.
        type: object
        properties:
          EffectiveDateTime:
            description: The date and time at which the facility specification instance becomes effective.
            type: string
            format: date-time
          TerminationDateTime:
            description: The date and time at which the facility specification instance is no longer in effect.
            format: date-time
            type: string
          FacilitySpecificationQuantity:
            description: The value for the specified parameter type.
            type: number
          FacilitySpecificationDateTime:
            description: The actual date and time value of the parameter.
            type: string
            format: date-time
          FacilitySpecificationIndicator:
            description: The actual indicator value of the parameter.
            type: boolean
          FacilitySpecificationText:
            description: The actual text value of the parameter.
            type: string
          UnitOfMeasureID:
            description: The unit for the quantity parameter, like metre (m in SI units system) for quantity Length.
            type: string
            pattern: ^[\w\-\.]+:reference-data\-\-UnitOfMeasure:[\w\-\.\:\%]+:[0-9]*$
          ParameterTypeID:
            description: Parameter type of property or characteristic.
            type: string
            pattern: ^[\w\-\.]+:reference-data\-\-ParameterType:[\w\-\.\:\%]+:[0-9]*$
    WellID:
      type: string
      format: uri
      description: In OSDU this is a record id matching ^[\w\-\.]+:master-data\-\-Well:[\w\-\.\:\%]+:[0-9]*$; here it is the NGSI-LD id of the Well entity (urn:ngsi-ld:Well:<namespace>:<code>).
      x-ngsi:
        type: Relationship
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WellID
    SequenceNumber:
      type: integer
      description: A number that indicates the order in which wellbores were drilled.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/SequenceNumber
    VerticalMeasurements:
      type: array
      description: List of all depths and elevations pertaining to the wellbore, like, plug back measured depth, total measured depth, KB elevation
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/VerticalMeasurements
      items:
        allOf:
        - VerticalMeasurementID:
            type: string
            description: The ID for a distinct vertical measurement within the Wellbore VerticalMeasurements array so that it may be referenced by other vertical measurements if necessary.
          RigID:
            type: string
            title: Rig ID
            description: The relationship to the rig, which was used while this vertical measurement was in active use.
            pattern: ^[\w\-\.]+:master-data\-\-Rig:[\w\-\.\:\%]+:[0-9]*$
        - EffectiveDateTime:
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
        title: Vertical Measurement ID
    DrillingReasons:
      type: array
      description: The history of drilling reasons of the wellbore.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/DrillingReasons
      items:
        title: AbstractWellboreDrillingReason
        description: Purpose for drilling a wellbore, which often is an indication of the level of risk.
        type: object
        properties:
          LaheeClassID:
            type: string
            title: Lahee Class ID
            description: The Lahee classification, based on the traditional, commonly accepted, scheme to categorize wells by the general degree of risk assumed by the operator at the time of drilling.
            pattern: ^[\w\-\.]+:reference-data\-\-LaheeClass:[\w\-\.\:\%]+:[0-9]*$
          DrillingReasonTypeID:
            type: string
            title: Drilling Reason Type ID
            description: Identifier of the drilling reason type for the corresponding time period.
            pattern: ^[\w\-\.]+:reference-data\-\-DrillingReasonType:[\w\-\.\:\%]+:[0-9]*$
          EffectiveDateTime:
            type: string
            title: Effective Date Time
            description: The date and time at which the event becomes effective.
            format: date-time
          TerminationDateTime:
            type: string
            title: Termination Date Time
            description: The date and time at which the event is no longer in effect.
            format: date-time
          Remark:
            type: string
            title: Remark
            description: A remark or comment explaining the drilling reason or LaheeClass assignment.
    WellboreReasonID:
      type: string
      description: The relationship to a reference-data record explaining the reason why this wellbore was drilled.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WellboreReasonID
      pattern: ^[\w\-\.]+:reference-data\-\-WellboreReason:[\w\-\.\:\%]+:[0-9]*$
    KickOffWellbore:
      type: string
      format: uri
      description: This is a pointer to the parent wellbore. The wellbore that starts from top has no parent. In OSDU this is a record id matching ^[\w\-\.]+:master-data\-\-Wellbore:[\w\-\.\:\%]+:[0-9]*$; here it is the NGSI-LD id of the Wellbore entity (urn:ngsi-ld:Wellbore:<namespace>:<code>).
      x-ngsi:
        type: Relationship
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/KickOffWellbore
    TrajectoryTypeID:
      type: string
      description: Profile Type [Wellbore Trajectory Type] is the general geometry of the wellbore relative to the vertical plane. The specific criteria for Profile Type may vary by operator or regulator. The facet value may change if conditions encountered during drilling are not what was planned or permitted.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/TrajectoryTypeID
      pattern: ^[\w\-\.]+:reference-data\-\-WellboreTrajectoryType:[\w\-\.\:\%]+:[0-9]*$
    DefinitiveTrajectoryID:
      type: string
      format: uri
      description: SRN of Wellbore Trajectory which is considered the authoritative or preferred version. In OSDU this is a record id matching ^[\w\-\.]+:work-product-component\-\-WellboreTrajectory:[\w\-\.\:\%]+:[0-9]*$; here it is the NGSI-LD id of the WellboreTrajectory entity (urn:ngsi-ld:WellboreTrajectory:<namespace>:<code>).
      x-ngsi:
        type: Relationship
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/DefinitiveTrajectoryID
    TargetFormation:
      type: string
      description: The Formation of interest for which the Wellbore is drilled to interact with. The Wellbore may terminate in a lower formation if the requirement is to drill through the entirety of the target formation, therefore this is not necessarily the Formation at TD.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/TargetFormation
      pattern: ^[\w\-\.]+:reference-data\-\-GeologicalFormation:[\w\-\.\:\%]+:[0-9]*$
    FormationNameAtTotalDepth:
      type: string
      description: The name of the formation encountered at total depth. The value is not controlled by any reference value list.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/FormationNameAtTotalDepth
    DefaultVerticalMeasurementID:
      type: string
      description: The default datum reference point, or zero depth point, used to determine other points vertically in a wellbore.  References an entry in the Vertical Measurements array of this wellbore.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/DefaultVerticalMeasurementID
    ProjectedBottomHoleLocation:
      title: AbstractSpatialLocation
      description: The bottom hole location of the wellbore denoted by a projected horizontal coordinate reference system (Horizontal CRS), such a UTM zone. 'Projected' in this property does not mean 'planned' or 'projected-to-bit'. If both GeographicBottomHoleLocation and ProjectedBottomHoleLocation properties are populated on this wellbore, they must identify the same point, just in different CRSs.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/ProjectedBottomHoleLocation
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
    GeographicBottomHoleLocation:
      title: AbstractSpatialLocation
      description: The bottom hole location of the wellbore denoted by a specified geographic horizontal coordinate reference system (Horizontal CRS), such as WGS84, NAD27, or ED50. If both GeographicBottomHoleLocation and ProjectedBottomHoleLocation properties are populated on this wellbore, they must identify the same point, just in different CRSs.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/GeographicBottomHoleLocation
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
    BusinessIntentionID:
      type: string
      description: Business Intention [Well Business Intention] is the general purpose for which resources are approved for drilling a new well or subsequent wellbore(s).
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/BusinessIntentionID
      pattern: ^[\w\-\.]+:reference-data\-\-WellBusinessIntention:[\w\-\.\:\%]+:[0-9]*$
    RoleID:
      type: string
      description: Role [Well Role] is the current purpose, whether planned or actual. If there are multiple Roles among a wellbore's components, the well may be assigned the facet value with the highest significance. The value of Role may change over the Life Cycle.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/RoleID
      pattern: ^[\w\-\.]+:reference-data\-\-WellRole:[\w\-\.\:\%]+:[0-9]*$
    InterestTypeID:
      type: string
      description: Business Interest [Well Interest Type] describes whether a company currently considers a wellbore entity or its data to be a real or planned asset, and if so, the nature of and motivation for that company's interest.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/InterestTypeID
      pattern: ^[\w\-\.]+:reference-data\-\-WellInterestType:[\w\-\.\:\%]+:[0-9]*$
    HistoricalInterests:
      type: array
      description: The list of past and present interests associated with the time period they were/are valid
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/HistoricalInterests
      items:
        type: object
        title: HistoricalInterest
        description: A 'well interest' at some time period as defined by effective and termination date.
        properties:
          InterestTypeID:
            type: string
            title: Interest Type ID
            description: Business Interest [Well Interest Type] describes whether a company currently considers a wellbore or its data to be a real or planned asset, and if so, the nature of and motivation for that company's interest.
            pattern: ^[\w\-\.]+:reference-data\-\-WellInterestType:[\w\-\.\:\%]+:[0-9]*$
          EffectiveDateTime:
            type: string
            title: Effective Date Time
            description: The date and time at which the well interest type becomes effective.
            format: date
          TerminationDateTime:
            type: string
            title: Termination Date Time
            description: The date and time at which the well interest type is no longer in effect.
            format: date
    WasBusinessInterestFinancialOperated:
      type: boolean
      description: Identifies, for the purpose of current use, if the Business Interest [Well Interest Type] for this Well has ever been FinancialOperated in the past.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WasBusinessInterestFinancialOperated
    WasBusinessInterestFinancialNonOperated:
      type: boolean
      description: Identifies, for the purpose of current use, if the Business Interest [Well Interest Type] for this Well has ever been FinancialNonOperated in the past.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WasBusinessInterestFinancialNonOperated
    WasBusinessInterestObligatory:
      type: boolean
      description: Identifies, for the purpose of current use, if the Business Interest [Well Interest Type] for this Well has ever been Obligatory in the past.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WasBusinessInterestObligatory
    WasBusinessInterestTechnical:
      type: boolean
      description: Identifies, for the purpose of current use, if the Business Interest [Well Interest Type] for this Well has ever been Technical in the past.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WasBusinessInterestTechnical
    PrimaryProductTypeID:
      type: string
      description: Product Type [Well Product Type] is the physical product(s) that can be attributed to any wellbore component. A Primary Product Significance identifies the Product Type that is most significant.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/PrimaryProductTypeID
      pattern: ^[\w\-\.]+:reference-data\-\-WellProductType:[\w\-\.\:\%]+:[0-9]*$
    SecondaryProductTypeID:
      type: string
      description: Product Type [Well Product Type] is the physical product(s) that can be attributed to any wellbore component. A Secondary Product Significance identifies the Product Type that is the second most significant.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/SecondaryProductTypeID
      pattern: ^[\w\-\.]+:reference-data\-\-WellProductType:[\w\-\.\:\%]+:[0-9]*$
    TertiaryProductTypeID:
      type: string
      description: Product Type [Well Product Type] is the physical product(s) that can be attributed to any wellbore component. A Tertiary Product Significance identifies the Product Type that is the third most significant.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/TertiaryProductTypeID
      pattern: ^[\w\-\.]+:reference-data\-\-WellProductType:[\w\-\.\:\%]+:[0-9]*$
    ShowProductTypeID:
      type: string
      description: Product Type [Well Product Type] is the physical product(s) that can be attributed to any wellbore component. A Show Product Significance identifies a Product Type present in non-commercial quantity.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/ShowProductTypeID
      pattern: ^[\w\-\.]+:reference-data\-\-WellProductType:[\w\-\.\:\%]+:[0-9]*$
    ConditionID:
      type: string
      description: Condition [Well Condition] is the operational state of a wellbore component relative to the Role [Well Role].
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/ConditionID
      pattern: ^[\w\-\.]+:reference-data\-\-WellCondition:[\w\-\.\:\%]+:[0-9]*$
    FluidDirectionID:
      type: string
      description: Fluid Direction [Well Fluid Direction] is the flow direction of the wellhead stream. The facet value can change over the life of the wellbore.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/FluidDirectionID
      pattern: ^[\w\-\.]+:reference-data\-\-WellFluidDirection:[\w\-\.\:\%]+:[0-9]*$
    OutcomeID:
      type: string
      description: Outcome [Well Drilling Outcome] is the result of attempting to accomplish the Business Intention [Well Business Intention].
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/OutcomeID
      pattern: ^[\w\-\.]+:reference-data\-\-WellBusinessIntentionOutcome:[\w\-\.\:\%]+:[0-9]*$
    StatusSummaryID:
      type: string
      description: Identifies the status of a wellbore component in a way that may combine and-or summarize concepts found in other status facets. For example, a Wellbore Status Summary of Gas Injector Shut-in, which contains commonly desired business information, combines concepts from Product Type, Fluid Direction, and Condition.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/StatusSummaryID
      pattern: ^[\w\-\.]+:reference-data\-\-WellStatusSummary:[\w\-\.\:\%]+:[0-9]*$
    WellboreCosts:
      type: array
      description: The array of WellActivityPhaseType and associated Cost values.
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/3/properties/WellboreCosts
      items:
        type: object
        title: WellboreCost
        description: A cost value associated to a WellActivityPhaseType value.
        properties:
          ActivityTypeID:
            type: string
            title: Well Activity Type ID
            description: The activity type, to which the Cost property is attributed to. The intended target reference-data type is WellActivityType; Wellbore:1.3.0 and Wellbore:1.4.0 used WellActivityPhaseType incorrectly.
            pattern: ^[\w\-\.]+:(reference-data\-\-WellActivityPhaseType|reference-data\-\-WellActivityType):[\w\-\.\:\%]+:[0-9]*$
          Cost:
            type: number
            title: Cost
            description: The cost value associated with the WellActivityPhaseType.
    ExtensionProperties:
      type: object
      description: ''
      x-ngsi:
        type: Property
        model: https://community.opengroup.org/osdu/data/data-definitions/-/raw/v0.30.1/Generated/master-data/Wellbore.1.5.1.json#/properties/data/allOf/4/properties/ExtensionProperties.
    location:
      type: object
      description: 'Geojson reference to the item. Not an OSDU attribute (Smart Data Models addition): the GeoJSON geometry of the first feature of the OSDU WGS 84 coordinates (SpatialLocation.Wgs84Coordinates), copied so that NGSI-LD geo-queries work. The OSDU structure is kept unchanged in SpatialLocation.'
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
  description: A hole in the ground extending from a point at the earth's surface to the maximum point of penetration. (OSDU kind osdu:wks:master-data--Wellbore:1.5.1, OSDU Data Definitions v0.30.1. The attributes of the record's `data` block are entity attributes, with their OSDU names verbatim; the record envelope keeps osduId (OSDU `id`), kind, tags, ancestry, meta and legal; acl, version and the system audit fields are left out. OSDU abstract schemas used by nested attributes are in $defs.)
  required:
  - id
  - type
  - kind
  x-version: 0.0.1
  x-model-tags: OSDU,OpenGroup,OilAndGas,Subsurface,Wellbore,Borehole,Facility
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/osdu-data-definitions/models/Wellbore/schema.json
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

#### Wellbore NGSI-v2 key-values Example

Here is an example of a Wellbore in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Wellbore:osdu:1013",
  "type": "Wellbore",
  "osduId": "osdu:master-data--Wellbore:1013",
  "kind": "osdu:wks:master-data--Wellbore:1.5.1",
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "osdu:reference-data--UnitOfMeasure:m:",
      "propertyNames": [
        "VerticalMeasurements[].VerticalMeasurement"
      ]
    }
  ],
  "NameAliases": [
    {
      "AliasName": "1013",
      "AliasNameTypeID": "osdu:reference-data--AliasNameType:UWI:"
    },
    {
      "AliasName": "AKM-11",
      "AliasNameTypeID": "osdu:reference-data--AliasNameType:BoreholeCode:"
    },
    {
      "AliasName": "OUDEGA-AKKRUM-11",
      "AliasNameTypeID": "osdu:reference-data--AliasNameType:Borehole:"
    }
  ],
  "GeoContexts": [
    {
      "GeoPoliticalEntityID": "osdu:master-data--GeoPoliticalEntity:Friesland_Province:",
      "GeoTypeID": "osdu:reference-data--GeoPoliticalEntityType:Province:"
    },
    {
      "GeoPoliticalEntityID": "osdu:master-data--GeoPoliticalEntity:Opsterland_Municipality:",
      "GeoTypeID": "osdu:reference-data--GeoPoliticalEntityType:Municipality:"
    },
    {
      "FieldID": "osdu:master-data--Field:Hemrik%20%28Akkrum%2011%29:",
      "GeoTypeID": "Field"
    }
  ],
  "SpatialLocation": {
    "AsIngestedCoordinates": {
      "type": "AnyCrsFeatureCollection",
      "CoordinateReferenceSystemID": "osdu:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::23031_EPSG::1311:",
      "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"name\":\"ED_1950_UTM_Zone_31N\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"}",
      "features": [
        {
          "type": "AnyCrsFeature",
          "geometry": {
            "type": "AnyCrsPoint",
            "coordinates": [
              712344.0,
              5879683.0
            ]
          },
          "properties": {}
        }
      ]
    },
    "Wgs84Coordinates": {
      "type": "FeatureCollection",
      "features": [
        {
          "type": "Feature",
          "geometry": {
            "type": "Point",
            "coordinates": [
              6.16483349,
              53.0226211
            ]
          },
          "properties": {}
        }
      ]
    }
  },
  "FacilityTypeID": "osdu:reference-data--FacilityType:Wellbore:",
  "InitialOperatorID": "urn:ngsi-ld:Organisation:osdu:Chevron",
  "CurrentOperatorID": "urn:ngsi-ld:Organisation:osdu:Tulip%20Oil%20Netherlands%20B.V.",
  "OperatingEnvironmentID": "osdu:reference-data--OperatingEnvironment:On:",
  "FacilityName": "1013",
  "FacilityStates": [
    {
      "FacilityStateTypeID": "osdu:reference-data--FacilityStateType:Abandoned:"
    }
  ],
  "FacilityEvents": [
    {
      "FacilityEventTypeID": "osdu:reference-data--FacilityEventType:Spud:",
      "EffectiveDateTime": "1978-08-10T00:00:00Z"
    },
    {
      "FacilityEventTypeID": "osdu:reference-data--FacilityEventType:TDReached:",
      "EffectiveDateTime": "1978-10-19T00:00:00Z"
    }
  ],
  "WellID": "urn:ngsi-ld:Well:osdu:1013",
  "SequenceNumber": 1,
  "VerticalMeasurements": [
    {
      "VerticalMeasurementID": "TD-Original",
      "VerticalMeasurement": 2513.0,
      "VerticalMeasurementTypeID": "osdu:reference-data--VerticalMeasurementType:TD:",
      "VerticalMeasurementPathID": "osdu:reference-data--VerticalMeasurementPath:MD:",
      "VerticalReferenceID": "Measured_From"
    },
    {
      "VerticalMeasurementID": "TVD",
      "VerticalMeasurement": 2467.99,
      "VerticalMeasurementTypeID": "osdu:reference-data--VerticalMeasurementType:TD:",
      "VerticalMeasurementPathID": "osdu:reference-data--VerticalMeasurementPath:TVD:",
      "VerticalReferenceID": "Measured_From"
    },
    {
      "VerticalMeasurementID": "Measured_From",
      "VerticalMeasurement": 11.5,
      "VerticalMeasurementTypeID": "osdu:reference-data--VerticalMeasurementType:RotaryTable:",
      "VerticalMeasurementPathID": "osdu:reference-data--VerticalMeasurementPath:Elevation:",
      "VerticalCRSID": "osdu:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5709:"
    }
  ],
  "DrillingReasons": [
    {
      "DrillingReasonTypeID": "osdu:reference-data--DrillingReasonType:EXP-HC:"
    }
  ],
  "TrajectoryTypeID": "osdu:reference-data--WellboreTrajectoryType:Deviated:",
  "DefaultVerticalMeasurementID": "Measured_From",
  "ProjectedBottomHoleLocation": {
    "AsIngestedCoordinates": {
      "type": "AnyCrsFeatureCollection",
      "CoordinateReferenceSystemID": "osdu:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::23031_EPSG::1311:",
      "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"name\":\"ED_1950_UTM_Zone_31N\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"}",
      "features": [
        {
          "type": "AnyCrsFeature",
          "geometry": {
            "type": "AnyCrsPoint",
            "coordinates": [
              712614.0,
              5879563.0
            ]
          },
          "properties": {}
        }
      ]
    }
  },
  "PrimaryProductTypeID": "osdu:reference-data--WellProductType:Gas:",
  "location": {
    "type": "Point",
    "coordinates": [
      6.16483349,
      53.0226211
    ]
  },
  "source": "Real open data: TNO / NLOG (Netherlands Oil and Gas portal, www.nlog.nl; NLOG claims no rights on the information and allows copying and redistribution) as prepared by OSDU in the open-test-data repository, rc--3.0.0/4-instances/TNO (Apache-2.0, https://community.opengroup.org/osdu/data/open-test-data). Record Wellbore/load_Wellbore.1.0.0_1013.json (schema osdu:wks:master-data--Wellbore:1.0.0) mapped to osdu:wks:master-data--Wellbore:1.5.1 by the Smart Data Models translator: UTC offset 'Z' added to FacilityEvents date-times; deprecated PrimaryMaterialID (MaterialType:Gas) replaced by PrimaryProductTypeID WellProductType:Gas as the schema instructs; record kind set to the current schema version."
}
```

</details>

#### Wellbore NGSI-v2 normalized Example

Here is an example of a Wellbore in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Wellbore:osdu:1013",
  "type": "Wellbore",
  "osduId": {
    "type": "Text",
    "value": "osdu:master-data--Wellbore:1013"
  },
  "kind": {
    "type": "Text",
    "value": "osdu:wks:master-data--Wellbore:1.5.1"
  },
  "meta": {
    "type": "StructuredValue",
    "value": [
      {
        "kind": "Unit",
        "name": "m",
        "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
        "unitOfMeasureID": "osdu:reference-data--UnitOfMeasure:m:",
        "propertyNames": [
          "VerticalMeasurements[].VerticalMeasurement"
        ]
      }
    ]
  },
  "NameAliases": {
    "type": "StructuredValue",
    "value": [
      {
        "AliasName": "1013",
        "AliasNameTypeID": "osdu:reference-data--AliasNameType:UWI:"
      },
      {
        "AliasName": "AKM-11",
        "AliasNameTypeID": "osdu:reference-data--AliasNameType:BoreholeCode:"
      },
      {
        "AliasName": "OUDEGA-AKKRUM-11",
        "AliasNameTypeID": "osdu:reference-data--AliasNameType:Borehole:"
      }
    ]
  },
  "GeoContexts": {
    "type": "StructuredValue",
    "value": [
      {
        "GeoPoliticalEntityID": "osdu:master-data--GeoPoliticalEntity:Friesland_Province:",
        "GeoTypeID": "osdu:reference-data--GeoPoliticalEntityType:Province:"
      },
      {
        "GeoPoliticalEntityID": "osdu:master-data--GeoPoliticalEntity:Opsterland_Municipality:",
        "GeoTypeID": "osdu:reference-data--GeoPoliticalEntityType:Municipality:"
      },
      {
        "FieldID": "osdu:master-data--Field:Hemrik%20%28Akkrum%2011%29:",
        "GeoTypeID": "Field"
      }
    ]
  },
  "SpatialLocation": {
    "type": "StructuredValue",
    "value": {
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "osdu:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::23031_EPSG::1311:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"name\":\"ED_1950_UTM_Zone_31N\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "geometry": {
              "type": "AnyCrsPoint",
              "coordinates": [
                712344.0,
                5879683.0
              ]
            },
            "properties": {}
          }
        ]
      },
      "Wgs84Coordinates": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                6.16483349,
                53.0226211
              ]
            },
            "properties": {}
          }
        ]
      }
    }
  },
  "FacilityTypeID": {
    "type": "Text",
    "value": "osdu:reference-data--FacilityType:Wellbore:"
  },
  "InitialOperatorID": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organisation:osdu:Chevron"
  },
  "CurrentOperatorID": {
    "type": "URL",
    "value": "urn:ngsi-ld:Organisation:osdu:Tulip%20Oil%20Netherlands%20B.V."
  },
  "OperatingEnvironmentID": {
    "type": "Text",
    "value": "osdu:reference-data--OperatingEnvironment:On:"
  },
  "FacilityName": {
    "type": "Text",
    "value": "1013"
  },
  "FacilityStates": {
    "type": "StructuredValue",
    "value": [
      {
        "FacilityStateTypeID": "osdu:reference-data--FacilityStateType:Abandoned:"
      }
    ]
  },
  "FacilityEvents": {
    "type": "StructuredValue",
    "value": [
      {
        "FacilityEventTypeID": "osdu:reference-data--FacilityEventType:Spud:",
        "EffectiveDateTime": "1978-08-10T00:00:00Z"
      },
      {
        "FacilityEventTypeID": "osdu:reference-data--FacilityEventType:TDReached:",
        "EffectiveDateTime": "1978-10-19T00:00:00Z"
      }
    ]
  },
  "WellID": {
    "type": "URL",
    "value": "urn:ngsi-ld:Well:osdu:1013"
  },
  "SequenceNumber": {
    "type": "Number",
    "value": 1
  },
  "VerticalMeasurements": {
    "type": "StructuredValue",
    "value": [
      {
        "VerticalMeasurementID": "TD-Original",
        "VerticalMeasurement": 2513.0,
        "VerticalMeasurementTypeID": "osdu:reference-data--VerticalMeasurementType:TD:",
        "VerticalMeasurementPathID": "osdu:reference-data--VerticalMeasurementPath:MD:",
        "VerticalReferenceID": "Measured_From"
      },
      {
        "VerticalMeasurementID": "TVD",
        "VerticalMeasurement": 2467.99,
        "VerticalMeasurementTypeID": "osdu:reference-data--VerticalMeasurementType:TD:",
        "VerticalMeasurementPathID": "osdu:reference-data--VerticalMeasurementPath:TVD:",
        "VerticalReferenceID": "Measured_From"
      },
      {
        "VerticalMeasurementID": "Measured_From",
        "VerticalMeasurement": 11.5,
        "VerticalMeasurementTypeID": "osdu:reference-data--VerticalMeasurementType:RotaryTable:",
        "VerticalMeasurementPathID": "osdu:reference-data--VerticalMeasurementPath:Elevation:",
        "VerticalCRSID": "osdu:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5709:"
      }
    ]
  },
  "DrillingReasons": {
    "type": "StructuredValue",
    "value": [
      {
        "DrillingReasonTypeID": "osdu:reference-data--DrillingReasonType:EXP-HC:"
      }
    ]
  },
  "TrajectoryTypeID": {
    "type": "Text",
    "value": "osdu:reference-data--WellboreTrajectoryType:Deviated:"
  },
  "DefaultVerticalMeasurementID": {
    "type": "Text",
    "value": "Measured_From"
  },
  "ProjectedBottomHoleLocation": {
    "type": "StructuredValue",
    "value": {
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "osdu:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::23031_EPSG::1311:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"name\":\"ED_1950_UTM_Zone_31N\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "geometry": {
              "type": "AnyCrsPoint",
              "coordinates": [
                712614.0,
                5879563.0
              ]
            },
            "properties": {}
          }
        ]
      }
    }
  },
  "PrimaryProductTypeID": {
    "type": "Text",
    "value": "osdu:reference-data--WellProductType:Gas:"
  },
  "location": {
    "type": "StructuredValue",
    "value": {
      "type": "Point",
      "coordinates": [
        6.16483349,
        53.0226211
      ]
    }
  },
  "source": {
    "type": "Text",
    "value": "Real open data: TNO / NLOG (Netherlands Oil and Gas portal, www.nlog.nl; NLOG claims no rights on the information and allows copying and redistribution) as prepared by OSDU in the open-test-data repository, rc--3.0.0/4-instances/TNO (Apache-2.0, https://community.opengroup.org/osdu/data/open-test-data). Record Wellbore/load_Wellbore.1.0.0_1013.json (schema osdu:wks:master-data--Wellbore:1.0.0) mapped to osdu:wks:master-data--Wellbore:1.5.1 by the Smart Data Models translator: UTC offset 'Z' added to FacilityEvents date-times; deprecated PrimaryMaterialID (MaterialType:Gas) replaced by PrimaryProductTypeID WellProductType:Gas as the schema instructs; record kind set to the current schema version."
  }
}
```

</details>

#### Wellbore NGSI-LD key-values Example

Here is an example of a Wellbore in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Wellbore:osdu:1013",
  "type": "Wellbore",
  "osduId": "osdu:master-data--Wellbore:1013",
  "kind": "osdu:wks:master-data--Wellbore:1.5.1",
  "meta": [
    {
      "kind": "Unit",
      "name": "m",
      "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
      "unitOfMeasureID": "osdu:reference-data--UnitOfMeasure:m:",
      "propertyNames": [
        "VerticalMeasurements[].VerticalMeasurement"
      ]
    }
  ],
  "NameAliases": [
    {
      "AliasName": "1013",
      "AliasNameTypeID": "osdu:reference-data--AliasNameType:UWI:"
    },
    {
      "AliasName": "AKM-11",
      "AliasNameTypeID": "osdu:reference-data--AliasNameType:BoreholeCode:"
    },
    {
      "AliasName": "OUDEGA-AKKRUM-11",
      "AliasNameTypeID": "osdu:reference-data--AliasNameType:Borehole:"
    }
  ],
  "GeoContexts": [
    {
      "GeoPoliticalEntityID": "osdu:master-data--GeoPoliticalEntity:Friesland_Province:",
      "GeoTypeID": "osdu:reference-data--GeoPoliticalEntityType:Province:"
    },
    {
      "GeoPoliticalEntityID": "osdu:master-data--GeoPoliticalEntity:Opsterland_Municipality:",
      "GeoTypeID": "osdu:reference-data--GeoPoliticalEntityType:Municipality:"
    },
    {
      "FieldID": "osdu:master-data--Field:Hemrik%20%28Akkrum%2011%29:",
      "GeoTypeID": "Field"
    }
  ],
  "SpatialLocation": {
    "AsIngestedCoordinates": {
      "type": "AnyCrsFeatureCollection",
      "CoordinateReferenceSystemID": "osdu:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::23031_EPSG::1311:",
      "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"name\":\"ED_1950_UTM_Zone_31N\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"}",
      "features": [
        {
          "type": "AnyCrsFeature",
          "geometry": {
            "type": "AnyCrsPoint",
            "coordinates": [
              712344.0,
              5879683.0
            ]
          },
          "properties": {}
        }
      ]
    },
    "Wgs84Coordinates": {
      "type": "FeatureCollection",
      "features": [
        {
          "type": "Feature",
          "geometry": {
            "type": "Point",
            "coordinates": [
              6.16483349,
              53.0226211
            ]
          },
          "properties": {}
        }
      ]
    }
  },
  "FacilityTypeID": "osdu:reference-data--FacilityType:Wellbore:",
  "InitialOperatorID": "urn:ngsi-ld:Organisation:osdu:Chevron",
  "CurrentOperatorID": "urn:ngsi-ld:Organisation:osdu:Tulip%20Oil%20Netherlands%20B.V.",
  "OperatingEnvironmentID": "osdu:reference-data--OperatingEnvironment:On:",
  "FacilityName": "1013",
  "FacilityStates": [
    {
      "FacilityStateTypeID": "osdu:reference-data--FacilityStateType:Abandoned:"
    }
  ],
  "FacilityEvents": [
    {
      "FacilityEventTypeID": "osdu:reference-data--FacilityEventType:Spud:",
      "EffectiveDateTime": "1978-08-10T00:00:00Z"
    },
    {
      "FacilityEventTypeID": "osdu:reference-data--FacilityEventType:TDReached:",
      "EffectiveDateTime": "1978-10-19T00:00:00Z"
    }
  ],
  "WellID": "urn:ngsi-ld:Well:osdu:1013",
  "SequenceNumber": 1,
  "VerticalMeasurements": [
    {
      "VerticalMeasurementID": "TD-Original",
      "VerticalMeasurement": 2513.0,
      "VerticalMeasurementTypeID": "osdu:reference-data--VerticalMeasurementType:TD:",
      "VerticalMeasurementPathID": "osdu:reference-data--VerticalMeasurementPath:MD:",
      "VerticalReferenceID": "Measured_From"
    },
    {
      "VerticalMeasurementID": "TVD",
      "VerticalMeasurement": 2467.99,
      "VerticalMeasurementTypeID": "osdu:reference-data--VerticalMeasurementType:TD:",
      "VerticalMeasurementPathID": "osdu:reference-data--VerticalMeasurementPath:TVD:",
      "VerticalReferenceID": "Measured_From"
    },
    {
      "VerticalMeasurementID": "Measured_From",
      "VerticalMeasurement": 11.5,
      "VerticalMeasurementTypeID": "osdu:reference-data--VerticalMeasurementType:RotaryTable:",
      "VerticalMeasurementPathID": "osdu:reference-data--VerticalMeasurementPath:Elevation:",
      "VerticalCRSID": "osdu:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5709:"
    }
  ],
  "DrillingReasons": [
    {
      "DrillingReasonTypeID": "osdu:reference-data--DrillingReasonType:EXP-HC:"
    }
  ],
  "TrajectoryTypeID": "osdu:reference-data--WellboreTrajectoryType:Deviated:",
  "DefaultVerticalMeasurementID": "Measured_From",
  "ProjectedBottomHoleLocation": {
    "AsIngestedCoordinates": {
      "type": "AnyCrsFeatureCollection",
      "CoordinateReferenceSystemID": "osdu:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::23031_EPSG::1311:",
      "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"name\":\"ED_1950_UTM_Zone_31N\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"}",
      "features": [
        {
          "type": "AnyCrsFeature",
          "geometry": {
            "type": "AnyCrsPoint",
            "coordinates": [
              712614.0,
              5879563.0
            ]
          },
          "properties": {}
        }
      ]
    }
  },
  "PrimaryProductTypeID": "osdu:reference-data--WellProductType:Gas:",
  "location": {
    "type": "Point",
    "coordinates": [
      6.16483349,
      53.0226211
    ]
  },
  "source": "Real open data: TNO / NLOG (Netherlands Oil and Gas portal, www.nlog.nl; NLOG claims no rights on the information and allows copying and redistribution) as prepared by OSDU in the open-test-data repository, rc--3.0.0/4-instances/TNO (Apache-2.0, https://community.opengroup.org/osdu/data/open-test-data). Record Wellbore/load_Wellbore.1.0.0_1013.json (schema osdu:wks:master-data--Wellbore:1.0.0) mapped to osdu:wks:master-data--Wellbore:1.5.1 by the Smart Data Models translator: UTC offset 'Z' added to FacilityEvents date-times; deprecated PrimaryMaterialID (MaterialType:Gas) replaced by PrimaryProductTypeID WellProductType:Gas as the schema instructs; record kind set to the current schema version.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/osdu-data-definitions/models/Wellbore/context.jsonld"
  ]
}
```

</details>

#### Wellbore NGSI-LD normalized Example

Here is an example of a Wellbore in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:Wellbore:osdu:1013",
  "type": "Wellbore",
  "osduId": {
    "type": "Property",
    "value": "osdu:master-data--Wellbore:1013"
  },
  "kind": {
    "type": "Property",
    "value": "osdu:wks:master-data--Wellbore:1.5.1"
  },
  "meta": {
    "type": "Property",
    "value": [
      {
        "kind": "Unit",
        "name": "m",
        "persistableReference": "{\"abcd\":{\"a\":0.0,\"b\":1.0,\"c\":1.0,\"d\":0.0},\"symbol\":\"m\",\"baseMeasurement\":{\"ancestry\":\"L\",\"type\":\"UM\"},\"type\":\"UAD\"}",
        "unitOfMeasureID": "osdu:reference-data--UnitOfMeasure:m:",
        "propertyNames": [
          "VerticalMeasurements[].VerticalMeasurement"
        ]
      }
    ]
  },
  "NameAliases": {
    "type": "Property",
    "value": [
      {
        "AliasName": "1013",
        "AliasNameTypeID": "osdu:reference-data--AliasNameType:UWI:"
      },
      {
        "AliasName": "AKM-11",
        "AliasNameTypeID": "osdu:reference-data--AliasNameType:BoreholeCode:"
      },
      {
        "AliasName": "OUDEGA-AKKRUM-11",
        "AliasNameTypeID": "osdu:reference-data--AliasNameType:Borehole:"
      }
    ]
  },
  "GeoContexts": {
    "type": "Property",
    "value": [
      {
        "GeoPoliticalEntityID": "osdu:master-data--GeoPoliticalEntity:Friesland_Province:",
        "GeoTypeID": "osdu:reference-data--GeoPoliticalEntityType:Province:"
      },
      {
        "GeoPoliticalEntityID": "osdu:master-data--GeoPoliticalEntity:Opsterland_Municipality:",
        "GeoTypeID": "osdu:reference-data--GeoPoliticalEntityType:Municipality:"
      },
      {
        "FieldID": "osdu:master-data--Field:Hemrik%20%28Akkrum%2011%29:",
        "GeoTypeID": "Field"
      }
    ]
  },
  "SpatialLocation": {
    "type": "Property",
    "value": {
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "osdu:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::23031_EPSG::1311:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"name\":\"ED_1950_UTM_Zone_31N\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "geometry": {
              "type": "AnyCrsPoint",
              "coordinates": [
                712344.0,
                5879683.0
              ]
            },
            "properties": {}
          }
        ]
      },
      "Wgs84Coordinates": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                6.16483349,
                53.0226211
              ]
            },
            "properties": {}
          }
        ]
      }
    }
  },
  "FacilityTypeID": {
    "type": "Property",
    "value": "osdu:reference-data--FacilityType:Wellbore:"
  },
  "InitialOperatorID": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organisation:osdu:Chevron"
  },
  "CurrentOperatorID": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Organisation:osdu:Tulip%20Oil%20Netherlands%20B.V."
  },
  "OperatingEnvironmentID": {
    "type": "Property",
    "value": "osdu:reference-data--OperatingEnvironment:On:"
  },
  "FacilityName": {
    "type": "Property",
    "value": "1013"
  },
  "FacilityStates": {
    "type": "Property",
    "value": [
      {
        "FacilityStateTypeID": "osdu:reference-data--FacilityStateType:Abandoned:"
      }
    ]
  },
  "FacilityEvents": {
    "type": "Property",
    "value": [
      {
        "FacilityEventTypeID": "osdu:reference-data--FacilityEventType:Spud:",
        "EffectiveDateTime": "1978-08-10T00:00:00Z"
      },
      {
        "FacilityEventTypeID": "osdu:reference-data--FacilityEventType:TDReached:",
        "EffectiveDateTime": "1978-10-19T00:00:00Z"
      }
    ]
  },
  "WellID": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Well:osdu:1013"
  },
  "SequenceNumber": {
    "type": "Property",
    "value": 1
  },
  "VerticalMeasurements": {
    "type": "Property",
    "value": [
      {
        "VerticalMeasurementID": "TD-Original",
        "VerticalMeasurement": 2513.0,
        "VerticalMeasurementTypeID": "osdu:reference-data--VerticalMeasurementType:TD:",
        "VerticalMeasurementPathID": "osdu:reference-data--VerticalMeasurementPath:MD:",
        "VerticalReferenceID": "Measured_From"
      },
      {
        "VerticalMeasurementID": "TVD",
        "VerticalMeasurement": 2467.99,
        "VerticalMeasurementTypeID": "osdu:reference-data--VerticalMeasurementType:TD:",
        "VerticalMeasurementPathID": "osdu:reference-data--VerticalMeasurementPath:TVD:",
        "VerticalReferenceID": "Measured_From"
      },
      {
        "VerticalMeasurementID": "Measured_From",
        "VerticalMeasurement": 11.5,
        "VerticalMeasurementTypeID": "osdu:reference-data--VerticalMeasurementType:RotaryTable:",
        "VerticalMeasurementPathID": "osdu:reference-data--VerticalMeasurementPath:Elevation:",
        "VerticalCRSID": "osdu:reference-data--CoordinateReferenceSystem:Vertical:EPSG::5709:"
      }
    ]
  },
  "DrillingReasons": {
    "type": "Property",
    "value": [
      {
        "DrillingReasonTypeID": "osdu:reference-data--DrillingReasonType:EXP-HC:"
      }
    ]
  },
  "TrajectoryTypeID": {
    "type": "Property",
    "value": "osdu:reference-data--WellboreTrajectoryType:Deviated:"
  },
  "DefaultVerticalMeasurementID": {
    "type": "Property",
    "value": "Measured_From"
  },
  "ProjectedBottomHoleLocation": {
    "type": "Property",
    "value": {
      "AsIngestedCoordinates": {
        "type": "AnyCrsFeatureCollection",
        "CoordinateReferenceSystemID": "osdu:reference-data--CoordinateReferenceSystem:BoundProjected:EPSG::23031_EPSG::1311:",
        "persistableReferenceCrs": "{\"authCode\":{\"auth\":\"EPSG\",\"code\":\"23031\"},\"name\":\"ED_1950_UTM_Zone_31N\",\"type\":\"LBC\",\"ver\":\"PE_10_3_1\",\"wkt\":\"PROJCS[\\\"ED_1950_UTM_Zone_31N\\\",GEOGCS[\\\"GCS_European_1950\\\",DATUM[\\\"D_European_1950\\\",SPHEROID[\\\"International_1924\\\",6378388.0,297.0]],PRIMEM[\\\"Greenwich\\\",0.0],UNIT[\\\"Degree\\\",0.0174532925199433]],PROJECTION[\\\"Transverse_Mercator\\\"],PARAMETER[\\\"False_Easting\\\",500000.0],PARAMETER[\\\"False_Northing\\\",0.0],PARAMETER[\\\"Central_Meridian\\\",3.0],PARAMETER[\\\"Scale_Factor\\\",0.9996],PARAMETER[\\\"Latitude_Of_Origin\\\",0.0],UNIT[\\\"Meter\\\",1.0],AUTHORITY[\\\"EPSG\\\",23031]]\"}",
        "features": [
          {
            "type": "AnyCrsFeature",
            "geometry": {
              "type": "AnyCrsPoint",
              "coordinates": [
                712614.0,
                5879563.0
              ]
            },
            "properties": {}
          }
        ]
      }
    }
  },
  "PrimaryProductTypeID": {
    "type": "Property",
    "value": "osdu:reference-data--WellProductType:Gas:"
  },
  "location": {
    "type": "GeoProperty",
    "value": {
      "type": "Point",
      "coordinates": [
        6.16483349,
        53.0226211
      ]
    }
  },
  "source": {
    "type": "Property",
    "value": "Real open data: TNO / NLOG (Netherlands Oil and Gas portal, www.nlog.nl; NLOG claims no rights on the information and allows copying and redistribution) as prepared by OSDU in the open-test-data repository, rc--3.0.0/4-instances/TNO (Apache-2.0, https://community.opengroup.org/osdu/data/open-test-data). Record Wellbore/load_Wellbore.1.0.0_1013.json (schema osdu:wks:master-data--Wellbore:1.0.0) mapped to osdu:wks:master-data--Wellbore:1.5.1 by the Smart Data Models translator: UTC offset 'Z' added to FacilityEvents date-times; deprecated PrimaryMaterialID (MaterialType:Gas) replaced by PrimaryProductTypeID WellProductType:Gas as the schema instructs; record kind set to the current schema version."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/osdu-data-definitions/models/Wellbore/context.jsonld"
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
