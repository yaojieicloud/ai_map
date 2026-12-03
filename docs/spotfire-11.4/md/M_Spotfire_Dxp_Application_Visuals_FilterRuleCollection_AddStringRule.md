# FilterRuleCollectionAddStringRule Method

| FilterRuleCollectionAddStringRule Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a string rule to the end of the collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public FilterRule AddStringRule( string expression, StringComparisonOperator comparisonOperator, ConditionValue value, bool hideMatchedItems )
```

##### Parameters
expressionType:SystemStringThe expression.comparisonOperatorType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringStringComparisonOperator](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_StringComparisonOperator.md)The comparison operator.valueType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)The value.hideMatchedItemsType:SystemBooleanShould matched elements be filtered out or in?
##### Return Value
Type:[FilterRule](T_Spotfire_Dxp_Application_Visuals_FilterRule.md)The rule that was added.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FilterRuleCollection Class](T_Spotfire_Dxp_Application_Visuals_FilterRuleCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)