# MarkerShapeWithAnchorPointOverride Method

| MarkerShapeWithAnchorPointOverride Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a new[MarkerShape](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)instance with an updated value for

            the[AnchorPointOverride](P_Spotfire_Dxp_Application_Visuals_MarkerShape_AnchorPointOverride.md)property.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public MarkerShape WithAnchorPointOverride( Nullable<PointF> anchorPoint )
```

##### Parameters
anchorPointType:SystemNullablePointFThe new value. The x and y values of the point will

            be clamped to the range [-0.5, 0.5]. Passing null to this method will reset the

            override and the default anchor point for the marker will be used.
##### Return Value
Type:[MarkerShape](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)A new[MarkerShape](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)instance.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5
## See Also

---

##### Reference
[MarkerShape Class](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)