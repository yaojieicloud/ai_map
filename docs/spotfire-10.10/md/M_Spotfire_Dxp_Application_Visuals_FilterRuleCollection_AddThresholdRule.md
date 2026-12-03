# FilterRuleCollectionAddThresholdRule Method

| FilterRuleCollectionAddThresholdRule Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a threshold rule to the end of the collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public FilterRule AddThresholdRule( string expression, RuleComparisonOperator comparisonOperator, ConditionValue value, bool hideMatchedItems )
```

##### Parameters
expressionType:SystemStringThe expression.comparisonOperatorType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringRuleComparisonOperator](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_RuleComparisonOperator.md)The comparison operator.valueType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)The threshold value.hideMatchedItemsType:SystemBooleanShould matched elements be filtered out or in?
##### Return Value
Type:[FilterRule](T_Spotfire_Dxp_Application_Visuals_FilterRule.md)The rule that was added.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FilterRuleCollection Class](T_Spotfire_Dxp_Application_Visuals_FilterRuleCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)