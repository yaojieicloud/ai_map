# BuiltInDataFunctionGeographicAreaOfPolygons Field

| BuiltInDataFunctionGeographicAreaOfPolygons Field | Spotfire 15.1 API Reference |
| --- | --- |
A built-in data function for calculating the area of polygons.
The function takes the following inputs: geo_data - A binary column containing the input geometry in a Well Known Binary (WKB) format.unit - A string containing the value of the unit for the area calculation. The area will be expressed in unit squared. Allowed units (case-insensitive and including different spelling and abbreviations): mmeterkmkilometermimilesftfeetcrs - A string or integer value containing a valid EPSG code (a value between 2000 and 32766), or a known projection for the coordinate reference system of the input data. Examples of known projections (case-insensitive): robinsonwinkel tripelweb mercatorgpswgs84method - A string value containing the method to use for the area calculation. Allowed methods (case-insensitive): geodesicplanarplanar_projection_crs - (Optional) A string or integer value parameter for specifying the projection CRS to use together with planar area calculation. Default is 6933.

Outputs:
Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static readonly BuiltInDataFunction GeographicAreaOfPolygons
```

##### Field Value
Type:[BuiltInDataFunction](T_Spotfire_Dxp_Data_DataFunctions_BuiltInDataFunction.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5
## See Also

---

##### Reference
[BuiltInDataFunction Class](T_Spotfire_Dxp_Data_DataFunctions_BuiltInDataFunction.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)