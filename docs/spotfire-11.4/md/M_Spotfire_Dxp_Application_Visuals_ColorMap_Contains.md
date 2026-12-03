# ColorMapContains Method

| ColorMapContains Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Determines whether the[ColorMap](T_Spotfire_Dxp_Application_Visuals_ColorMap.md)contains a color for a specific category.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColorMap Class](T_Spotfire_Dxp_Application_Visuals_ColorMap.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)