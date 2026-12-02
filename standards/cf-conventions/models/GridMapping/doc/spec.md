<!-- 10-Header -->
[![Smart Data Models](https://smartdatamodels.org/wp-content/uploads/2022/01/SmartDataModels_logo.png "Logo")](https://smartdatamodels.org)

Entity: GridMapping
===================
<!-- /10-Header -->

<!-- 15-License -->
[Open License](https://spdx.org/licenses/CC0-1.0.html)

[document generated automatically](https://docs.google.com/presentation/d/e/2PACX-1vTs-Ng5dIAwkg91oTTUdt8ua7woBXhPnwavZ0FxgR8BsAI_Ek3C5q97Nd94HS8KhP-r_quD4H0fgyt3/pub?start=false&loop=false&delayms=3000#slide=id.gb715ace035_0_60)
<!-- /15-License -->

<!-- 20-Description -->
Global description: **A grid mapping variable of a CF-netCDF dataset: a container for the attributes that define the coordinate reference system / map projection of the data (CF Metadata Conventions 1.13, Section 5.6 and Appendix F). Attribute names are kept verbatim except 'source' -&gt; 'cfSource' and 'location' -&gt; 'cfLocation'.**

version: 0.0.1
<!-- /20-Description -->

<!-- 30-PropertiesList -->
## List of properties

<sup><sub>[*] If there is not a type in an attribute is because it could have several types or different formats/patterns</sub></sup>

- `id[uri]`: Unique identifier of the entity.
- `type[string]`: NGSI-LD Entity type. It must be equal to 'GridMapping'
- `dateCreated[date-time]`: Entity creation timestamp. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `dateModified[date-time]`: Timestamp of the last modification. Model: [https://schema.org/DateTime](https://schema.org/DateTime)
- `source[string]`: A sequence of characters giving the original source of the entity data.
- `dataProvider[string]`: A sequence of characters identifying the provider of the harmonised data entity.
- `variableName[string]`: Name of the netCDF variable in the dataset (the name that CF attributes such as coordinates, bounds, grid_mapping or ancillary_variables refer to). Smart Data Models addition: in netCDF this is the variable's name, not an attribute. Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#_naming_conventions](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#_naming_conventions)
- `refDataset[uri]`: Reference to the Dataset (netCDF file) that contains this variable. Smart Data Models addition (in CF the variable is part of the file).
- `azimuth_of_central_line[*]`: Specifies a horizontal angle measured in degrees clockwise from North. Used by certain projections (e.g., Oblique Mercator) to define the orientation of the map projection relative to a reference direction. (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/azimuth_of_central_line](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/azimuth_of_central_line)
- `crs_wkt[string]`: This optional attribute may be used to specify multiple coordinate system properties in well-known text (WKT) format. The syntax must conform to the WKT format as specified in reference [OGC_WKT-CRS]. Use of the crs_wkt attribute is described in section 5.6.1. (CF 1.13 Appendix F, Table F.1: type string.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/crs_wkt](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/crs_wkt)
- `earth_radius[*]`: Used to specify the radius, in metres, of the spherical figure used to approximate the shape of the Earth. This attribute should be specified for those projected coordinate reference systems in which the X-Y cartesian coordinates have been derived using a spherical Earth approximation. If the cartesian coordinates were derived using an ellipsoid, this attribute should not be defined. Example: 6371007, which is the radius of the GRS 1980 Authalic Sphere. (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/earth_radius](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/earth_radius)
- `false_easting[*]`: Applied to all abscissa values in the rectangular coordinates for a map projection in order to eliminate negative numbers. Expressed in the unit of the coordinate variable identified by the standard name projection_x_coordinate. If false_easting is not provided it is assumed to be 0. The formula to convert from the coordinate value as written in the projection_x_coordinate (xf) to a value (x0) used in a transformation without false_easting, i.e. false_easting= 0, is: x0 = xf -false_easting (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/false_easting](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/false_easting)
- `false_northing[*]`: Applied to all ordinate values in the rectangular coordinates for a map projection in order to eliminate negative numbers. Expressed in the unit of the coordinate variable identified by the standard name projection_y_coordinate. If false_northing is not provided it is assumed to be 0. The formula to convert from the coordinate value as written in the projection_y_coordinate (yf) to a value (y0) used in a transformation without false_northing, i.e. false_northing= 0, is: y0 = yf -false_northing (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/false_northing](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/false_northing)
- `fixed_angle_axis[string]`: Indicates the axis on which the view is fixed in a hypothetical gimbal view model of the Earth, as used in the geostationary grid mapping. It corresponds to the inner-gimbal axis of the gimbal view model, whose axis of rotation moves about the outer-gimbal axis. This value can adopt two values, x or y, corresponding with the Earth’s E-W or N-S axis, respectively. The counterpart to this attribute is sweep_angle_axis. If set to x, sweep_angle_axis is y, and vice versa. If one of the attributes fixed_angle_axis or sweep_angle_axis is provided, the other is not mandatory, as they can be used to infer each other. (CF 1.13 Appendix F, Table F.1: type string.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/fixed_angle_axis](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/fixed_angle_axis)
- `geographic_crs_name[string]`: The name of the geographic coordinate reference system. Corresponds to a OGC WKT GEOGCS node name. (CF 1.13 Appendix F, Table F.1: type string.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/geographic_crs_name](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/geographic_crs_name)
- `geoid_name[string]`: The name of the estimate or model of the geoid being used as a datum, e.g. GEOID12B. Corresponds to an OGC WKT VERT_DATUM name. The geoid is the surface of constant geopotential that the ocean would follow if it were at rest. This attribute and geopotential_datum_name cannot both be specified. (CF 1.13 Appendix F, Table F.1: type string.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/geoid_name](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/geoid_name)
- `geopotential_datum_name[string]`: The name of an estimated surface of constant geopotential being used as a datum, e.g. NAVD88. Such a surface is often called an equipotential surface in geodesy. Corresponds to an OGC WKT VERT_DATUM name. This attribute and geoid_name cannot both be specified. (CF 1.13 Appendix F, Table F.1: type string.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/geopotential_datum_name](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/geopotential_datum_name)
- `grid_mapping_name[string]`: The name used to identify the grid mapping. The 17 grid mappings of Appendix F. (CF 1.13 Appendix F, Table F.1: type string.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/grid_mapping_name](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/grid_mapping_name)
- `grid_north_pole_latitude[*]`: True latitude (degrees_north) of the north pole of the rotated grid. (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/grid_north_pole_latitude](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/grid_north_pole_latitude)
- `grid_north_pole_longitude[*]`: True longitude (degrees_east) of the north pole of the rotated grid. (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/grid_north_pole_longitude](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/grid_north_pole_longitude)
- `horizontal_datum_name[string]`: The name of the geodetic (horizontal) datum, which corresponds to the procedure used to measure positions on the surface of the Earth. Valid datum names and their associated parameters are given in horiz_datum.csv (OGC_DATUM_NAME column), following Table 2 in [CF-WKT]. The valid names are obtained by transforming the EPSG name using the following rules (used by OGR and Cadcorp): convert all non alphanumeric characters (including +) to underscores, then strip any leading, trailing or repeating underscores. This is to ensure that named datums can be correctly identified for precise datum transformations (see [CF-WKT] for more details). Corresponds to a OGC WKT DATUM node name. (CF 1.13 Appendix F, Table F.1: type string.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/horizontal_datum_name](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/horizontal_datum_name)
- `indexing_scheme[string]`: The HEALPix cell indexing scheme, either nested, ring, nuniq, or zuniq. See HEALPix for more detailed definitions. (CF 1.13 Appendix F, Table F.1: type string.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/indexing_scheme](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/indexing_scheme)
- `inverse_flattening[*]`: Used to specify the inverse flattening (1/f) of the ellipsoidal figure associated with the geodetic datum and used to approximate the shape of the Earth. The flattening (f) of the ellipsoid is related to the semi-major and semi-minor axes by the formula f = (a-b)/a. In the case of a spherical Earth this attribute should be omitted or set to zero. Example: 298.257222101 for the GRS 1980 ellipsoid. (Note: By convention the dimensions of an ellipsoid are specified using either the semi-major and semi-minor axis lengths, or the semi-major axis length and the inverse flattening. If all three attributes are specified then the supplied values must be consistent with the aforementioned formula.) (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/inverse_flattening](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/inverse_flattening)
- `latitude_of_projection_origin[*]`: The latitude (degrees_north) chosen as the origin of rectangular coordinates for a map projection. Domain: -90.0 &lt;= latitude_of_projection_origin &lt;= 90.0 (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/latitude_of_projection_origin](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/latitude_of_projection_origin)
- `refinement_level[integer]`: The refinement level of the grid within the HEALPix hierarchy, starting at 0 for the base tessellation with 12 cells globally, 1 for the next level with 48 cells globally, etc. (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/refinement_level](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/refinement_level)
- `longitude_of_central_meridian[*]`: The line of longitude (degrees_east) at the center of a map projection generally used as the basis for constructing the projection. Domain: -180.0 &lt;= longitude_of_central_meridian &lt; 180.0 (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/longitude_of_central_meridian](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/longitude_of_central_meridian)
- `longitude_of_prime_meridian[*]`: Specifies the longitude, with respect to Greenwich, of the prime meridian associated with the geodetic datum. The prime meridian defines the origin from which longitude values are determined. Not to be confused with the projection origin longitude (cf. longitude_of_projection_origin, a.k.a. central meridian) which defines the longitude of the map projection origin. Domain: + -180.0 &lt;= longitude_of_prime_meridian &lt; 180.0 decimal degrees. Default = 0.0 (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/longitude_of_prime_meridian](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/longitude_of_prime_meridian)
- `longitude_of_projection_origin[*]`: The longitude (degrees_east) chosen as the origin of rectangular coordinates for a map projection. Domain: + -180.0 &lt;= longitude_of_projection_origin &lt; 180.0 (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/longitude_of_projection_origin](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/longitude_of_projection_origin)
- `north_pole_grid_longitude[*]`: Longitude (degrees) of the true north pole in the rotated grid. (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/north_pole_grid_longitude](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/north_pole_grid_longitude)
- `perspective_point_height[*]`: Records the height, in metres, of the map projection perspective point above the ellipsoid (or sphere). Used by perspective-type map projections, for example the Vertical Perspective Projection, which may be used to simulate the view from a Meteosat satellite. (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/perspective_point_height](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/perspective_point_height)
- `prime_meridian_name[string]`: The name of the prime meridian associated with the geodetic datum. Valid names are given in prime_meridian.csv, following Table 2 in [CF-WKT]. Corresponds to a OGC WKT PRIMEM node name. (CF 1.13 Appendix F, Table F.1: type string.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/prime_meridian_name](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/prime_meridian_name)
- `projected_crs_name[string]`: The name of the projected coordinate reference system. Corresponds to a OGC WKT PROJCS node name. (CF 1.13 Appendix F, Table F.1: type string.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/projected_crs_name](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/projected_crs_name)
- `reference_ellipsoid_name[string]`: The name of the reference ellipsoid. Valid names are given in ellipsoid.csv, following Table 2 in [CF-WKT]. Corresponds to a OGC WKT SPHEROID node name. (CF 1.13 Appendix F, Table F.1: type string.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/reference_ellipsoid_name](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/reference_ellipsoid_name)
- `scale_factor_at_central_meridian[*]`: A multiplier for reducing a distance obtained from a map by computation or scaling to the actual distance along the central meridian. Domain: scale_factor_at_central_meridian &gt; 0.0 (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/scale_factor_at_central_meridian](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/scale_factor_at_central_meridian)
- `scale_factor_at_projection_origin[*]`: A multiplier for reducing a distance obtained from a map by computation or scaling to the actual distance at the projection origin. Domain: scale_factor_at_projection_origin &gt; 0.0 (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/scale_factor_at_projection_origin](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/scale_factor_at_projection_origin)
- `semi_major_axis[*]`: Specifies the length, in metres, of the semi-major axis of the ellipsoidal figure associated with the geodetic datum and used to approximate the shape of the Earth. Commonly denoted using the symbol a. In the case of a spherical Earth approximation this attribute defines the radius of the Earth. See also the inverse_flattening attribute. (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/semi_major_axis](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/semi_major_axis)
- `semi_minor_axis[*]`: Specifies the length, in metres, of the semi-minor axis of the ellipsoidal figure associated with the geodetic datum and used to approximate the shape of the Earth. Commonly denoted using the symbol b. In the case of a spherical Earth approximation this attribute should be omitted (the preferred option) or else set equal to the value of the semi_major_axis attribute. See also the inverse_flattening attribute. (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/semi_minor_axis](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/semi_minor_axis)
- `standard_parallel[*]`: Specifies the line, or lines, of latitude at which the developable map projection surface (plane, cone, or cylinder) touches the reference sphere or ellipsoid used to represent the Earth. Since there is zero scale distortion along a standard parallel it is also referred to as a latitude of true scale. In the situation where a conical developable surface intersects the reference ellipsoid there are two standard parallels, in which case this attribute can be used as a vector to record both latitude values, with the additional convention that the standard parallel nearest the pole (N or S) is provided first. Domain: -90.0 &lt;= standard_parallel &lt;= 90.0 (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/standard_parallel](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/standard_parallel)
- `sweep_angle_axis[string]`: Indicates the axis on which the view sweeps in a hypothetical gimbal view model of the Earth, as used in the geostationary grid mapping. It corresponds to the outer-gimbal axis of the gimbal view model, about whose axis of rotation the gimbal-gimbal axis moves. This value can adopt two values, x or y, corresponding with the Earth’s E-W or N-S axis, respectively. The counterpart to this attribute is fixed_angle_axis. If set to x, fixed_angle_axis is y, and vice versa. If one of the attributes fixed_angle_axis or sweep_angle_axis is provided, the other is not mandatory, as they can be used to infer each other. (CF 1.13 Appendix F, Table F.1: type string.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/sweep_angle_axis](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/sweep_angle_axis)
- `towgs84[array]`: This indicates a list of up to 7 Bursa Wolf transformation parameters., which can be used to approximate a transformation from the horizontal datum to the WGS84 datum. More precise datum transformations can be done with datum shift grids. Represented as a double-precision array, with 3, 6 or 7 values (if there are less than 7 values the remaining are considered to be zero). Corresponds to a OGC WKT TOWGS84 node. (CF 1.13 Appendix F, Table F.1: type numeric.). Model: [https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/towgs84](https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/towgs84)
<!-- /30-PropertiesList -->

<!-- 35-RequiredProperties -->
Required properties

- `grid_mapping_name`
- `id`
- `type`
- `variableName`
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
GridMapping:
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
      - GridMapping
      description: NGSI-LD Entity type. It must be equal to 'GridMapping'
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
    variableName:
      type: string
      description: 'Name of the netCDF variable in the dataset (the name that CF attributes such as coordinates, bounds, grid_mapping or ancillary_variables refer to). Smart Data Models addition: in netCDF this is the variable''s name, not an attribute.'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#_naming_conventions
    refDataset:
      type: string
      format: uri
      description: Reference to the Dataset (netCDF file) that contains this variable. Smart Data Models addition (in CF the variable is part of the file).
      x-ngsi:
        type: Relationship
    azimuth_of_central_line:
      description: 'Specifies a horizontal angle measured in degrees clockwise from North. Used by certain projections (e.g., Oblique Mercator) to define the orientation of the map projection relative to a reference direction. (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/azimuth_of_central_line
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    crs_wkt:
      description: 'This optional attribute may be used to specify multiple coordinate system properties in well-known text (WKT) format. The syntax must conform to the WKT format as specified in reference [OGC_WKT-CRS]. Use of the crs_wkt attribute is described in section 5.6.1. (CF 1.13 Appendix F, Table F.1: type string.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/crs_wkt
      type: string
    earth_radius:
      description: 'Used to specify the radius, in metres, of the spherical figure used to approximate the shape of the Earth. This attribute should be specified for those projected coordinate reference systems in which the X-Y cartesian coordinates have been derived using a spherical Earth approximation. If the cartesian coordinates were derived using an ellipsoid, this attribute should not be defined. Example: 6371007, which is the radius of the GRS 1980 Authalic Sphere. (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/earth_radius
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    false_easting:
      description: 'Applied to all abscissa values in the rectangular coordinates for a map projection in order to eliminate negative numbers. Expressed in the unit of the coordinate variable identified by the standard name projection_x_coordinate. If false_easting is not provided it is assumed to be 0. The formula to convert from the coordinate value as written in the projection_x_coordinate (xf) to a value (x0) used in a transformation without false_easting, i.e. false_easting= 0, is: x0 = xf -false_easting (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/false_easting
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    false_northing:
      description: 'Applied to all ordinate values in the rectangular coordinates for a map projection in order to eliminate negative numbers. Expressed in the unit of the coordinate variable identified by the standard name projection_y_coordinate. If false_northing is not provided it is assumed to be 0. The formula to convert from the coordinate value as written in the projection_y_coordinate (yf) to a value (y0) used in a transformation without false_northing, i.e. false_northing= 0, is: y0 = yf -false_northing (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/false_northing
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    fixed_angle_axis:
      description: 'Indicates the axis on which the view is fixed in a hypothetical gimbal view model of the Earth, as used in the geostationary grid mapping. It corresponds to the inner-gimbal axis of the gimbal view model, whose axis of rotation moves about the outer-gimbal axis. This value can adopt two values, x or y, corresponding with the Earth’s E-W or N-S axis, respectively. The counterpart to this attribute is sweep_angle_axis. If set to x, sweep_angle_axis is y, and vice versa. If one of the attributes fixed_angle_axis or sweep_angle_axis is provided, the other is not mandatory, as they can be used to infer each other. (CF 1.13 Appendix F, Table F.1: type string.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/fixed_angle_axis
      type: string
      enum:
      - x
      - y
    geographic_crs_name:
      description: 'The name of the geographic coordinate reference system. Corresponds to a OGC WKT GEOGCS node name. (CF 1.13 Appendix F, Table F.1: type string.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/geographic_crs_name
      type: string
    geoid_name:
      description: 'The name of the estimate or model of the geoid being used as a datum, e.g. GEOID12B. Corresponds to an OGC WKT VERT_DATUM name. The geoid is the surface of constant geopotential that the ocean would follow if it were at rest. This attribute and geopotential_datum_name cannot both be specified. (CF 1.13 Appendix F, Table F.1: type string.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/geoid_name
      type: string
    geopotential_datum_name:
      description: 'The name of an estimated surface of constant geopotential being used as a datum, e.g. NAVD88. Such a surface is often called an equipotential surface in geodesy. Corresponds to an OGC WKT VERT_DATUM name. This attribute and geoid_name cannot both be specified. (CF 1.13 Appendix F, Table F.1: type string.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/geopotential_datum_name
      type: string
    grid_mapping_name:
      description: 'The name used to identify the grid mapping. The 17 grid mappings of Appendix F. (CF 1.13 Appendix F, Table F.1: type string.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/grid_mapping_name
      type: string
      enum:
      - albers_conical_equal_area
      - azimuthal_equidistant
      - geostationary
      - healpix
      - lambert_azimuthal_equal_area
      - lambert_conformal_conic
      - lambert_cylindrical_equal_area
      - latitude_longitude
      - mercator
      - oblique_mercator
      - orthographic
      - polar_stereographic
      - rotated_latitude_longitude
      - sinusoidal
      - stereographic
      - transverse_mercator
      - vertical_perspective
    grid_north_pole_latitude:
      description: 'True latitude (degrees_north) of the north pole of the rotated grid. (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/grid_north_pole_latitude
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    grid_north_pole_longitude:
      description: 'True longitude (degrees_east) of the north pole of the rotated grid. (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/grid_north_pole_longitude
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    horizontal_datum_name:
      description: 'The name of the geodetic (horizontal) datum, which corresponds to the procedure used to measure positions on the surface of the Earth. Valid datum names and their associated parameters are given in horiz_datum.csv (OGC_DATUM_NAME column), following Table 2 in [CF-WKT]. The valid names are obtained by transforming the EPSG name using the following rules (used by OGR and Cadcorp): convert all non alphanumeric characters (including +) to underscores, then strip any leading, trailing or repeating underscores. This is to ensure that named datums can be correctly identified for precise datum transformations (see [CF-WKT] for more details). Corresponds to a OGC WKT DATUM node name. (CF 1.13 Appendix F, Table F.1: type string.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/horizontal_datum_name
      type: string
    indexing_scheme:
      description: 'The HEALPix cell indexing scheme, either nested, ring, nuniq, or zuniq. See HEALPix for more detailed definitions. (CF 1.13 Appendix F, Table F.1: type string.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/indexing_scheme
      type: string
      enum:
      - nested
      - ring
      - nuniq
      - zuniq
    inverse_flattening:
      description: 'Used to specify the inverse flattening (1/f) of the ellipsoidal figure associated with the geodetic datum and used to approximate the shape of the Earth. The flattening (f) of the ellipsoid is related to the semi-major and semi-minor axes by the formula f = (a-b)/a. In the case of a spherical Earth this attribute should be omitted or set to zero. Example: 298.257222101 for the GRS 1980 ellipsoid. (Note: By convention the dimensions of an ellipsoid are specified using either the semi-major and semi-minor axis lengths, or the semi-major axis length and the inverse flattening. If all three attributes are specified then the supplied values must be consistent with the aforementioned formula.) (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/inverse_flattening
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    latitude_of_projection_origin:
      description: 'The latitude (degrees_north) chosen as the origin of rectangular coordinates for a map projection. Domain: -90.0 <= latitude_of_projection_origin <= 90.0 (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/latitude_of_projection_origin
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    refinement_level:
      description: 'The refinement level of the grid within the HEALPix hierarchy, starting at 0 for the base tessellation with 12 cells globally, 1 for the next level with 48 cells globally, etc. (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/refinement_level
      type: integer
      minimum: 0
    longitude_of_central_meridian:
      description: 'The line of longitude (degrees_east) at the center of a map projection generally used as the basis for constructing the projection. Domain: -180.0 <= longitude_of_central_meridian < 180.0 (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/longitude_of_central_meridian
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    longitude_of_prime_meridian:
      description: 'Specifies the longitude, with respect to Greenwich, of the prime meridian associated with the geodetic datum. The prime meridian defines the origin from which longitude values are determined. Not to be confused with the projection origin longitude (cf. longitude_of_projection_origin, a.k.a. central meridian) which defines the longitude of the map projection origin. Domain: + -180.0 <= longitude_of_prime_meridian < 180.0 decimal degrees. Default = 0.0 (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/longitude_of_prime_meridian
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    longitude_of_projection_origin:
      description: 'The longitude (degrees_east) chosen as the origin of rectangular coordinates for a map projection. Domain: + -180.0 <= longitude_of_projection_origin < 180.0 (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/longitude_of_projection_origin
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    north_pole_grid_longitude:
      description: 'Longitude (degrees) of the true north pole in the rotated grid. (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/north_pole_grid_longitude
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    perspective_point_height:
      description: 'Records the height, in metres, of the map projection perspective point above the ellipsoid (or sphere). Used by perspective-type map projections, for example the Vertical Perspective Projection, which may be used to simulate the view from a Meteosat satellite. (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/perspective_point_height
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    prime_meridian_name:
      description: 'The name of the prime meridian associated with the geodetic datum. Valid names are given in prime_meridian.csv, following Table 2 in [CF-WKT]. Corresponds to a OGC WKT PRIMEM node name. (CF 1.13 Appendix F, Table F.1: type string.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/prime_meridian_name
      type: string
    projected_crs_name:
      description: 'The name of the projected coordinate reference system. Corresponds to a OGC WKT PROJCS node name. (CF 1.13 Appendix F, Table F.1: type string.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/projected_crs_name
      type: string
    reference_ellipsoid_name:
      description: 'The name of the reference ellipsoid. Valid names are given in ellipsoid.csv, following Table 2 in [CF-WKT]. Corresponds to a OGC WKT SPHEROID node name. (CF 1.13 Appendix F, Table F.1: type string.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/reference_ellipsoid_name
      type: string
    scale_factor_at_central_meridian:
      description: 'A multiplier for reducing a distance obtained from a map by computation or scaling to the actual distance along the central meridian. Domain: scale_factor_at_central_meridian > 0.0 (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/scale_factor_at_central_meridian
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    scale_factor_at_projection_origin:
      description: 'A multiplier for reducing a distance obtained from a map by computation or scaling to the actual distance at the projection origin. Domain: scale_factor_at_projection_origin > 0.0 (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/scale_factor_at_projection_origin
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    semi_major_axis:
      description: 'Specifies the length, in metres, of the semi-major axis of the ellipsoidal figure associated with the geodetic datum and used to approximate the shape of the Earth. Commonly denoted using the symbol a. In the case of a spherical Earth approximation this attribute defines the radius of the Earth. See also the inverse_flattening attribute. (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/semi_major_axis
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    semi_minor_axis:
      description: 'Specifies the length, in metres, of the semi-minor axis of the ellipsoidal figure associated with the geodetic datum and used to approximate the shape of the Earth. Commonly denoted using the symbol b. In the case of a spherical Earth approximation this attribute should be omitted (the preferred option) or else set equal to the value of the semi_major_axis attribute. See also the inverse_flattening attribute. (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/semi_minor_axis
      anyOf:
      - type: number
      - type: array
        items:
          type: number
    standard_parallel:
      description: 'Specifies the line, or lines, of latitude at which the developable map projection surface (plane, cone, or cylinder) touches the reference sphere or ellipsoid used to represent the Earth. Since there is zero scale distortion along a standard parallel it is also referred to as a latitude of true scale. In the situation where a conical developable surface intersects the reference ellipsoid there are two standard parallels, in which case this attribute can be used as a vector to record both latitude values, with the additional convention that the standard parallel nearest the pole (N or S) is provided first. Domain: -90.0 <= standard_parallel <= 90.0 (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/standard_parallel
      anyOf:
      - type: number
        minimum: -90
        maximum: 90
      - type: array
        items:
          type: number
          minimum: -90
          maximum: 90
        minItems: 1
        maxItems: 2
    sweep_angle_axis:
      description: 'Indicates the axis on which the view sweeps in a hypothetical gimbal view model of the Earth, as used in the geostationary grid mapping. It corresponds to the outer-gimbal axis of the gimbal view model, about whose axis of rotation the gimbal-gimbal axis moves. This value can adopt two values, x or y, corresponding with the Earth’s E-W or N-S axis, respectively. The counterpart to this attribute is fixed_angle_axis. If set to x, fixed_angle_axis is y, and vice versa. If one of the attributes fixed_angle_axis or sweep_angle_axis is provided, the other is not mandatory, as they can be used to infer each other. (CF 1.13 Appendix F, Table F.1: type string.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/sweep_angle_axis
      type: string
      enum:
      - x
      - y
    towgs84:
      description: 'This indicates a list of up to 7 Bursa Wolf transformation parameters., which can be used to approximate a transformation from the horizontal datum to the WGS84 datum. More precise datum transformations can be done with datum shift grids. Represented as a double-precision array, with 3, 6 or 7 values (if there are less than 7 values the remaining are considered to be zero). Corresponds to a OGC WKT TOWGS84 node. (CF 1.13 Appendix F, Table F.1: type numeric.)'
      x-ngsi:
        type: Property
        model: https://cfconventions.org/Data/cf-conventions/cf-conventions-1.13/cf-conventions.html#appendix-grid-mappings/towgs84
      type: array
      items:
        type: number
      minItems: 3
      maxItems: 7
  type: object
  description: 'A grid mapping variable of a CF-netCDF dataset: a container for the attributes that define the coordinate reference system / map projection of the data (CF Metadata Conventions 1.13, Section 5.6 and Appendix F). Attribute names are kept verbatim except ''source'' -> ''cfSource'' and ''location'' -> ''cfLocation''.'
  required:
  - id
  - type
  - variableName
  - grid_mapping_name
  x-version: 0.0.1
  x-model-tags: CF,CFConventions,netCDF,Climate,Forecast,Earth observation,Environment
  x-model-schema: https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cf-conventions/models/GridMapping/schema.json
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

#### GridMapping NGSI-v2 key-values Example

Here is an example of a GridMapping in JSON format as key-values. This is compatible with NGSI-v2 when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GridMapping:psl.noaa.gov:NARR:Dailies:monolevel:air.2m.2024:Lambert_Conformal",
  "type": "GridMapping",
  "variableName": "Lambert_Conformal",
  "refDataset": "urn:ngsi-ld:Dataset:psl.noaa.gov:NARR:Dailies:monolevel:air.2m.2024",
  "false_easting": 5632642.22547,
  "false_northing": 4612545.65137,
  "grid_mapping_name": "lambert_conformal_conic",
  "latitude_of_projection_origin": 50.0,
  "longitude_of_central_meridian": -107.0,
  "standard_parallel": [
    50.0,
    50.0
  ],
  "source": "NOAA PSL THREDDS/OPeNDAP header of NCEP North American Regional Reanalysis (NARR) daily mean 2 m air temperature, https://psl.noaa.gov/thredds/dodsC/Datasets/NARR/Dailies/monolevel/air.2m.2024.nc.das, NOAA/NCEP data (US Government work, no use restrictions; PSL asks for the acknowledgement 'NARR data provided by the NOAA PSL, Boulder, Colorado, USA, from their website at https://psl.noaa.gov'). Only CF attributes are kept; the file's non-CF attributes are left out."
}
```

</details>

#### GridMapping NGSI-v2 normalized Example

Here is an example of a GridMapping in JSON format as normalized. This is compatible with NGSI-v2 when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GridMapping:psl.noaa.gov:NARR:Dailies:monolevel:air.2m.2024:Lambert_Conformal",
  "type": "GridMapping",
  "variableName": {
    "type": "Text",
    "value": "Lambert_Conformal"
  },
  "refDataset": {
    "type": "URL",
    "value": "urn:ngsi-ld:Dataset:psl.noaa.gov:NARR:Dailies:monolevel:air.2m.2024"
  },
  "false_easting": {
    "type": "Number",
    "value": 5632642.22547
  },
  "false_northing": {
    "type": "Number",
    "value": 4612545.65137
  },
  "grid_mapping_name": {
    "type": "Text",
    "value": "lambert_conformal_conic"
  },
  "latitude_of_projection_origin": {
    "type": "Number",
    "value": 50.0
  },
  "longitude_of_central_meridian": {
    "type": "Number",
    "value": -107.0
  },
  "standard_parallel": {
    "type": "StructuredValue",
    "value": [
      50.0,
      50.0
    ]
  },
  "source": {
    "type": "Text",
    "value": "NOAA PSL THREDDS/OPeNDAP header of NCEP North American Regional Reanalysis (NARR) daily mean 2 m air temperature, https://psl.noaa.gov/thredds/dodsC/Datasets/NARR/Dailies/monolevel/air.2m.2024.nc.das, NOAA/NCEP data (US Government work, no use restrictions; PSL asks for the acknowledgement 'NARR data provided by the NOAA PSL, Boulder, Colorado, USA, from their website at https://psl.noaa.gov'). Only CF attributes are kept; the file's non-CF attributes are left out."
  }
}
```

</details>

#### GridMapping NGSI-LD key-values Example

Here is an example of a GridMapping in JSON-LD format as key-values. This is compatible with NGSI-LD when using `options=keyValues` and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GridMapping:psl.noaa.gov:NARR:Dailies:monolevel:air.2m.2024:Lambert_Conformal",
  "type": "GridMapping",
  "variableName": "Lambert_Conformal",
  "refDataset": "urn:ngsi-ld:Dataset:psl.noaa.gov:NARR:Dailies:monolevel:air.2m.2024",
  "false_easting": 5632642.22547,
  "false_northing": 4612545.65137,
  "grid_mapping_name": "lambert_conformal_conic",
  "latitude_of_projection_origin": 50.0,
  "longitude_of_central_meridian": -107.0,
  "standard_parallel": [
    50.0,
    50.0
  ],
  "source": "NOAA PSL THREDDS/OPeNDAP header of NCEP North American Regional Reanalysis (NARR) daily mean 2 m air temperature, https://psl.noaa.gov/thredds/dodsC/Datasets/NARR/Dailies/monolevel/air.2m.2024.nc.das, NOAA/NCEP data (US Government work, no use restrictions; PSL asks for the acknowledgement 'NARR data provided by the NOAA PSL, Boulder, Colorado, USA, from their website at https://psl.noaa.gov'). Only CF attributes are kept; the file's non-CF attributes are left out.",
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cf-conventions/models/GridMapping/context.jsonld"
  ]
}
```

</details>

#### GridMapping NGSI-LD normalized Example

Here is an example of a GridMapping in JSON-LD format as normalized. This is compatible with NGSI-LD when not using options and returns the context data of an individual entity.

<details><summary><strong>show/hide example</strong></summary>

```json
{
  "id": "urn:ngsi-ld:GridMapping:psl.noaa.gov:NARR:Dailies:monolevel:air.2m.2024:Lambert_Conformal",
  "type": "GridMapping",
  "variableName": {
    "type": "Property",
    "value": "Lambert_Conformal"
  },
  "refDataset": {
    "type": "Relationship",
    "object": "urn:ngsi-ld:Dataset:psl.noaa.gov:NARR:Dailies:monolevel:air.2m.2024"
  },
  "false_easting": {
    "type": "Property",
    "value": 5632642.22547
  },
  "false_northing": {
    "type": "Property",
    "value": 4612545.65137
  },
  "grid_mapping_name": {
    "type": "Property",
    "value": "lambert_conformal_conic"
  },
  "latitude_of_projection_origin": {
    "type": "Property",
    "value": 50.0
  },
  "longitude_of_central_meridian": {
    "type": "Property",
    "value": -107.0
  },
  "standard_parallel": {
    "type": "Property",
    "value": [
      50.0,
      50.0
    ]
  },
  "source": {
    "type": "Property",
    "value": "NOAA PSL THREDDS/OPeNDAP header of NCEP North American Regional Reanalysis (NARR) daily mean 2 m air temperature, https://psl.noaa.gov/thredds/dodsC/Datasets/NARR/Dailies/monolevel/air.2m.2024.nc.das, NOAA/NCEP data (US Government work, no use restrictions; PSL asks for the acknowledgement 'NARR data provided by the NOAA PSL, Boulder, Colorado, USA, from their website at https://psl.noaa.gov'). Only CF attributes are kept; the file's non-CF attributes are left out."
  },
  "@context": [
    "https://raw.githubusercontent.com/smart-data-models/Candidates/master/standards/cf-conventions/models/GridMapping/context.jsonld"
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
