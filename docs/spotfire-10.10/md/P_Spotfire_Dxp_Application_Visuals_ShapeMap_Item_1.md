# ShapeMapItem Property (Object)

| ShapeMapItem Property (Object) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the shape for a category.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public MarkerShape this[ params Object[] categories ] { get; set; }
```

##### Parameters
categoriesType:SystemObjectThe data value(s) for a category.
##### Return Value
Type:[MarkerShape](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)The shape for the category.
## Examples

---
The following sample shows how to set the shape for the categories

            "male" and "female":C#
```csharp
plot.ShapeAxis.ShapeMap["male"] = new MarkerShape(MarkerType.Square); plot.ShapeAxis.ShapeMap["female"] = new MarkerShape(MarkerType.Circle);
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ShapeMap Class](T_Spotfire_Dxp_Application_Visuals_ShapeMap.md)Item Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)