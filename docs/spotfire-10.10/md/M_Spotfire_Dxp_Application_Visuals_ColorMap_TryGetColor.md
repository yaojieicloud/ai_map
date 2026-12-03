# ColorMapTryGetColor Method

| ColorMapTryGetColor Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get the color for a given category, returningtrueupon success.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColorMap Class](T_Spotfire_Dxp_Application_Visuals_ColorMap.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)