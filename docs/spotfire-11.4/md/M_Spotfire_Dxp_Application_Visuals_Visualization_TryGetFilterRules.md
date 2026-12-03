# VisualizationTryGetFilterRules Method

| VisualizationTryGetFilterRules Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Try to get the filter rules for the plot.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Visualization Class](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)