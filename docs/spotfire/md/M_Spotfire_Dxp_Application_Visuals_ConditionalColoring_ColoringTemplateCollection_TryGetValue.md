# ColoringTemplateCollectionTryGetValue Method

| ColoringTemplateCollectionTryGetValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get the[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)with the specified name, returningtrueupon success.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetValue( string name, out Coloring value )
```

##### Parameters
nameType:SystemStringThe name to look for.valueType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringColoring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)An item with specified name, if found; otherwise, null.
##### Return Value
Type:Booleantrueif this instance contains an item with the specified name; otherwise,false.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColoringTemplateCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)