# IconRuleCollectionAddThresholdRule Method

| IconRuleCollectionAddThresholdRule Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a threshold color rule to the end of the collection.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public IconRule AddThresholdRule( RuleComparisonOperator comparisonOperator, ConditionValue value, Color color, MarkerShape shape )
```

##### Parameters
comparisonOperatorType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringRuleComparisonOperator](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_RuleComparisonOperator.md)The comparison operator.valueType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)The threshold value.colorType:System.DrawingColorThe color of the icon rendered if the rule matches.shapeType:[Spotfire.Dxp.Application.VisualsMarkerShape](T_Spotfire_Dxp_Application_Visuals_MarkerShape.md)The shape of the icon rendered if the rule matches.
##### Return Value
Type:[IconRule](T_Spotfire_Dxp_Application_Visuals_Miniatures_IconRule.md)The rule that was added.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IconRuleCollection Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_IconRuleCollection.md)[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)