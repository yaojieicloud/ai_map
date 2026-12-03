# FilterRuleCollectionAddTopNRule Method (String, Int32, Boolean)

| FilterRuleCollectionAddTopNRule Method (String, Int32, Boolean) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a top N rule to the end of the collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public FilterRule AddTopNRule( string expression, int rank, bool hideMatchedItems )
```

##### Parameters
expressionType:SystemStringThe expression.rankType:SystemInt32An integer specifying the rank of the added rule.hideMatchedItemsType:SystemBooleanShould matched elements be filtered out or in?
##### Return Value
Type:[FilterRule](T_Spotfire_Dxp_Application_Visuals_FilterRule.md)The rule that was added.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FilterRuleCollection Class](T_Spotfire_Dxp_Application_Visuals_FilterRuleCollection.md)AddTopNRule Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)