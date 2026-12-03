# BuiltInDataFunctionGeographicNearestNeighbors2 Field

| BuiltInDataFunctionGeographicNearestNeighbors2 Field | Spotfire 15.1 API Reference |
| --- | --- |
A built-in data function for calculating nearest neighbors for a given set of points either within

             the set or with respect to a second set of points.
The function takes the following inputs: crs - A string or integer value containing a valid EPSG code (a value between 2000 and 32766), or a known projection for the coordinate reference system of the input data. Examples of known projections (case-insensitive): robinsonwinkel tripelweb mercatorgpswgs84distance_metric - The method to use for calculating distances. For the CRS WGS84 (standard latitude/longitude) the metric can have the following values: haversine (the great circle distance)haversine_r (modified with variable radius)geodesic (most accurate but slowest) For a projected CRS (for example, web mercator) the only available metric is cartesian. point1_first_coordinate - A numeric column representing the first coordinate to express the point's location. If the CRS is projected, this will be the X (easting) coordinate. If the CRS is geographic, this will be the longitude of the point.point1_second_coordinate - A numeric column representing the second coordinate to express the point's location. If the CRS is projected, this will be the Y (northing) coordinate. If the CRS is geographic, this will be the latitude of the point.point1_id - An integer or string column identifying each point in the first set of coordinates.distance_unit - The unit to specify the calculated distances and buffer. Allowed units (case-insensitive and including different spelling and abbreviations): meterskmmilesdistance_buffer - (Optional) A number indicating the maximum distance to return. It will be expressed in the selected distance unit. Default is None. If less than or equal to zero, it will be changed to None (that is, all distances will be returned).number_of_neighbors - (Optional) The number of nearest neighbors to return for each point. Default is 1.point2_first_coordinate - (Optional) A numeric column representing the first coordinate to express the point's location. If the CRS is projected, this will be the X (easting) coordinate. If the CRS is geographic, this will be the longitude of the point. Default is None. Only specify this parameter if distances should be calculated between two distinct data sets.point2_second_coordinate - (Optional) A numeric column representing the second coordinate to express the point's location. If the CRS is projected, this will be the Y (northing) coordinate. If the CRS is geographic, this will be the latitude of the point. Default is None. Only specify this parameter if distances should becalculated between two distinct data sets.point2_id - (Optional) An integer or string column identifying each point in the first set of coordinates. Default is None. Only specify this parameter if distances should be calculated between two distinct data sets.

Outputs: nearest_neighborsA data table representing the nearest neighbor information.
Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static readonly BuiltInDataFunction GeographicNearestNeighbors2
```

##### Field Value
Type:[BuiltInDataFunction](T_Spotfire_Dxp_Data_DataFunctions_BuiltInDataFunction.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6
## See Also

---

##### Reference
[BuiltInDataFunction Class](T_Spotfire_Dxp_Data_DataFunctions_BuiltInDataFunction.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)