# GeographicExtentCreate Method (Projection, Double, Double, Double, Double)

| GeographicExtentCreate Method (Projection, Double, Double, Double, Double) | Spotfire 15.1 API Reference |
| --- | --- |
Creates an extent with the provided limiting points.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[GeographicExtent Class](T_Spotfire_Dxp_Application_Visuals_Maps_GeographicExtent.md)Create Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)