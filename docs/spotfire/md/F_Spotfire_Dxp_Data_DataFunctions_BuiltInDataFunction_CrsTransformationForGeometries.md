# BuiltInDataFunctionCrsTransformationForGeometries Field

| BuiltInDataFunctionCrsTransformationForGeometries Field | Spotfire 15.1 API Reference |
| --- | --- |
A built-in data function for transforming geometries between different Coordinate Reference Systems (CRS).
The function takes the following inputs: geo_data - A binary column containing the input geometry in a Well Known Binary (WKB) format.source_crs - The coordinate reference system (CRS) of the input geometry column. A string or integer value containing a valid EPSG code (a value between 2000 and 32766), or a known projection for the coordinate reference system of the input data.target_crs - The target coordinate reference system (CRS), that is, the CRS you want to project the geometry column to. A string or integer value containing a valid EPSG code (a value between 2000 and 32766), or a known projection for the coordinate reference system of the resulting data.

Examples of known projections (case-insensitive): robinsonwinkel tripelweb mercatorgpswgs84

Outputs:
Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static readonly BuiltInDataFunction CrsTransformationForGeometries
```

##### Field Value
Type:[BuiltInDataFunction](T_Spotfire_Dxp_Data_DataFunctions_BuiltInDataFunction.md)
## Version Information

---

##### 
Supported in: 14.5
## See Also

---

##### Reference
[BuiltInDataFunction Class](T_Spotfire_Dxp_Data_DataFunctions_BuiltInDataFunction.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)