# ColorMapContains Method

| ColorMapContains Method | Spotfire 15.1 API Reference |
| --- | --- |
Determines whether the[ColorMap](T_Spotfire_Dxp_Application_Visuals_ColorMap.md)contains a color for a specific category.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Contains( CategoryKey category )
```

##### Parameters
categoryType:[Spotfire.Dxp.Application.VisualsCategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)A[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)object identifying the category.
##### Return Value
Type:Booleantrueif there is a color for the given category; otherwise,false.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColorMap Class](T_Spotfire_Dxp_Application_Visuals_ColorMap.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)