# ColoringAddThresholdColorRule Method

| ColoringAddThresholdColorRule Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a threshold color rule to the end of the collection.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public ThresholdColorRule AddThresholdColorRule( RuleComparisonOperator comparisonOperator, ConditionValue value, Color color )
```

##### Parameters
comparisonOperatorType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringRuleComparisonOperator](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_RuleComparisonOperator.md)The comparison operator.valueType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)The threshold value.colorType:System.DrawingColorThe color.
##### Return Value
Type:[ThresholdColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ThresholdColorRule.md)The rule that was added.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Coloring Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)