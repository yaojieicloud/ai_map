# CalculatedValueRuleCollectionAddStringRule Method (StringComparisonOperator, ConditionValue, Color, FontStyle)

| CalculatedValueRuleCollectionAddStringRule Method (StringComparisonOperator, ConditionValue, Color, FontStyle) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Adds a string color rule to the end of the collection.Namespace:[Spotfire.Dxp.Application.Visuals.Miniatures](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("This API will not work on Linux. Please use AddStringRule with FontStyleFlags instead.")] public CalculatedValueRule AddStringRule( StringComparisonOperator comparisonOperator, ConditionValue value, Color color, FontStyle fontStyle )
```

##### Parameters
comparisonOperatorType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringStringComparisonOperator](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_StringComparisonOperator.md)The comparison operator.valueType:[Spotfire.Dxp.Application.Visuals.ConditionalColoringConditionValue](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ConditionValue.md)The value.colorType:System.DrawingColorThe color.fontStyleType:System.DrawingFontStyleThe font style.
##### Return Value
Type:[CalculatedValueRule](T_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRule.md)The rule that was added.
## Version Information

---

##### 
Supported in: 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5
## See Also

---

##### Reference
[CalculatedValueRuleCollection Class](T_Spotfire_Dxp_Application_Visuals_Miniatures_CalculatedValueRuleCollection.md)AddStringRule Overload[Spotfire.Dxp.Application.Visuals.Miniatures Namespace](N_Spotfire_Dxp_Application_Visuals_Miniatures.md)