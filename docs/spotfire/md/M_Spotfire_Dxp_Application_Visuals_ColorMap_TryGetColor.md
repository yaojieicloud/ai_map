# ColorMapTryGetColor Method

| ColorMapTryGetColor Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the color for a given category, returningtrueupon success.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetColor( CategoryKey category, out Color color )
```

##### Parameters
categoryType:[Spotfire.Dxp.Application.VisualsCategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)A[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)object identifying the category.colorType:System.DrawingColorWhen this method returns, contains the color associated with 

            the specified category, if one is found; otherwiseColor.Empty.
##### Return Value
Type:Booleantrueif this instance contains a color for the specified category; otherwise,false.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColorMap Class](T_Spotfire_Dxp_Application_Visuals_ColorMap.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)