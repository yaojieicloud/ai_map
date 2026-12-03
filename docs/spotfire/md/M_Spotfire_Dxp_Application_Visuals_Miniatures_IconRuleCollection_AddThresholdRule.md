# IconRuleCollectionAddThresholdRule Method

| IconRuleCollectionAddThresholdRule Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a threshold color rule to the end of the collection.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[IconRuleCollection Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_IconRuleCollection.md)[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)