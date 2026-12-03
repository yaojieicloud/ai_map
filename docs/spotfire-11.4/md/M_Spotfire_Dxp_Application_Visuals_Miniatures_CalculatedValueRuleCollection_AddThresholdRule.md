# CalculatedValueRuleCollectionAddThresholdRule Method

| CalculatedValueRuleCollectionAddThresholdRule Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a threshold color rule to the end of the collection.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public CalculatedValueRule AddThresholdRule( RuleComparisonOperator comparisonOperator, ConditionValue value, Color color, FontStyle fontStyle )
```

##### Parameters
comparisonOperatorType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringRuleComparisonOperator](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_RuleComparisonOperator.md)The comparison operator.valueType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)The threshold value.colorType:System.DrawingColorThe color.fontStyleType:System.DrawingFontStyleThe font style.
##### Return Value
Type:[CalculatedValueRule](T_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRule.md)The rule that was added.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculatedValueRuleCollection Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection.md)[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)