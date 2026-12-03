# ColoringTemplateCollectionTryGetValue Method

| ColoringTemplateCollectionTryGetValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)with the specified name, returningtrueupon success.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColoringTemplateCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)