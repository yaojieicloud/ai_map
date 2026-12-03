# GeographicExtentCreate Method (Projection, Double, Double, Double, Double)

| GeographicExtentCreate Method (Projection, Double, Double, Double, Double) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates an extent with the provided limiting points.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static GeographicExtent Create( Projection projection, double west, double south, double east, double north )
```

##### Parameters
projectionType:[Spotfire.Dxp.Application.Visuals.MapsProjection](T_Spotfire_Dxp_Application_Visuals_Maps_Projection.md)The[Projection](P_Spotfire_Dxp_Application_Visuals_Maps_GeographicExtent_Projection.md)in which the limits are expressed.westType:SystemDoubleThe west.southType:SystemDoubleThe south.eastType:SystemDoubleThe east.northType:SystemDoubleThe north.
##### Return Value
Type:[GeographicExtent](T_Spotfire_Dxp_Application_Visuals_Maps_GeographicExtent.md)The new extent.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[GeographicExtent Class](T_Spotfire_Dxp_Application_Visuals_Maps_GeographicExtent.md)Create Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)