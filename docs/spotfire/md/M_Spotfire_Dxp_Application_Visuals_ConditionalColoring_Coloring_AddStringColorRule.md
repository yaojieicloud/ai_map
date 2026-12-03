# ColoringAddStringColorRule Method

| ColoringAddStringColorRule Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a string color rule to the end of the collection.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public StringColorRule AddStringColorRule( StringComparisonOperator comparisonOperator, ConditionValue value, Color color )
```

##### Parameters
comparisonOperatorType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringStringComparisonOperator](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_StringComparisonOperator.md)The comparison operator.valueType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)The value.colorType:System.DrawingColorThe color.
##### Return Value
Type:[StringColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_StringColorRule.md)The rule that was added.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Coloring Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)