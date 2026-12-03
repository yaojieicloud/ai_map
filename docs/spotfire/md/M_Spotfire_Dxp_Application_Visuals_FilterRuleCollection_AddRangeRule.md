# FilterRuleCollectionAddRangeRule Method

| FilterRuleCollectionAddRangeRule Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a range rule to the end of the collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public FilterRule AddRangeRule( string expression, ConditionValue startValue, ConditionValue endValue, bool hideMatchedItems )
```

##### Parameters
expressionType:SystemStringThe expression.startValueType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)The start value.endValueType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)The end value.hideMatchedItemsType:SystemBooleanShould matched elements be filtered out or in?
##### Return Value
Type:[FilterRule](T_Spotfire_Dxp_Application_Visuals_FilterRule.md)The rule that was added.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FilterRuleCollection Class](T_Spotfire_Dxp_Application_Visuals_FilterRuleCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)