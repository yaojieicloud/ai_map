# BuiltInDataFunctionCrsTransformationForCoordinates2 Field

| BuiltInDataFunctionCrsTransformationForCoordinates2 Field | Spotfire 15.1 API Reference |
| --- | --- |
A built-in data function for transforming coordinates between different Coordinate Reference Systems (CRS).
The function takes the following inputs: x_or_longitude - A column containing the first coordinate value to transform. If the CRS is projected, this will be the X (easting) coordinate. If the CRS is geographic, this will be the longitude of the point.y_or_latitude - A column containing the second coordinate value to transform. If the CRS is projected, this will be the Y (northing) coordinate. If the CRS is geographic, this will be the latitude of the point.source_crs - The coordinate reference system (CRS) of the input coordinates. A string or integer value containing a valid EPSG code (a value between 2000 and 32766), or a known projection for the coordinate reference system of the input data.target_crs - The target coordinate reference system (CRS), that is, the CRS you want to project the coordinate columns to. A string or integer value containing a valid EPSG code (a value between 2000 and 32766), or a known projection for the coordinate reference system of the resulting data.

Examples of known projections (case-insensitive): robinsonwinkel tripelweb mercatorgpswgs84

Outputs:
Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static readonly BuiltInDataFunction CrsTransformationForCoordinates2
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