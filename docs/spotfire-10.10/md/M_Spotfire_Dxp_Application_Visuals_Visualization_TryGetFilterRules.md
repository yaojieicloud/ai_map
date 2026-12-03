# VisualizationTryGetFilterRules Method

| VisualizationTryGetFilterRules Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Try to get the filter rules for the plot.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool TryGetFilterRules( out FilterRuleCollection filterRules )
```

##### Parameters
filterRulesType:[Spotfire.Dxp.Application.VisualsFilterRuleCollection](T_Spotfire_Dxp_Application_Visuals_FilterRuleCollection.md)The FilterRuleCollection or null if filter rules are not supported
##### Return Value
Type:Booleanfalseif this visualization does not support filter, 

            rules, otherwisetrue.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Visualization Class](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)