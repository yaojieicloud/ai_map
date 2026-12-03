# MarkerShapeAnchorPointOverride Property

| MarkerShapeAnchorPointOverride Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the anchor point override. Valid coordinates are in the range [-0.5, 0.5].

            (-0.5, -0.5) is the top left corner of the image, and (0, 0) is at the center.

            By default, this property is null, which implies the anchor point is derived from

            the marker type. For the built-in markers, this is (0, 0).Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Nullable<PointF> AnchorPointOverride { get; }
```

##### Property Value
Type:NullablePointF
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5
## See Also

---

##### Reference
[MarkerShape Class](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)