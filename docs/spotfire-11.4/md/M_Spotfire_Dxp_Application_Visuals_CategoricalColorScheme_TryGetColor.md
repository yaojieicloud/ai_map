# CategoricalColorSchemeTryGetColor Method

| CategoricalColorSchemeTryGetColor Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Tries to get the color for a given category.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use Coloring instead.")] public bool TryGetColor( CategoryKey key, out Color color )
```

##### Parameters
keyType:[Spotfire.Dxp.Application.VisualsCategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)The category key.colorType:System.DrawingColorThe color.
##### Return Value
Type:Booleantrue if a color was found; otherwise false.
## Version Information

---

##### 
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[CategoricalColorScheme Class](T_Spotfire_Dxp_Application_Visuals_CategoricalColorScheme.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)