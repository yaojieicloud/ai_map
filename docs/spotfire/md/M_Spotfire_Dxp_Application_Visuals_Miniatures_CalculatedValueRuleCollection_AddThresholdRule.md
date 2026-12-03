# CalculatedValueRuleCollectionAddThresholdRule Method (RuleComparisonOperator, ConditionValue, Color, FontStyleFlags)

| CalculatedValueRuleCollectionAddThresholdRule Method (RuleComparisonOperator, ConditionValue, Color, FontStyleFlags) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a threshold color rule to the end of the collection.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public CalculatedValueRule AddThresholdRule( RuleComparisonOperator comparisonOperator, ConditionValue value, Color color, FontStyleFlags fontStyleFlags )
```

##### Parameters
comparisonOperatorType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringRuleComparisonOperator](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_RuleComparisonOperator.md)The comparison operator.valueType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)The threshold value.colorType:System.DrawingColorThe color.fontStyleFlagsType:[Spotfire.Dxp.Framework.StylesFontStyleFlags](T_Spotfire_Dxp_Framework_Styles_FontStyleFlags.md)The font style.
##### Return Value
Type:[CalculatedValueRule](T_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRule.md)The rule that was added.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5
## See Also

---

##### Reference
[CalculatedValueRuleCollection Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection.md)AddThresholdRule Overload[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)