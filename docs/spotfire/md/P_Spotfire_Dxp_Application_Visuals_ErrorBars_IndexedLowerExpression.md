# ErrorBarsIndexedLowerExpression Property

| ErrorBarsIndexedLowerExpression Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the indexed Lower Expression property.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IndexedExpression IndexedLowerExpression { get; }
```

##### Property Value
Type:[IndexedExpression](T_Spotfire_Dxp_Application_Visuals_IndexedExpression.md)The indexed Lower Expression property.
## Remarks

---
The indexed lower expression property is used instead of the[LowerExpression](P_Spotfire_Dxp_Application_Visuals_ErrorBars_LowerExpression.md)property when there

             are multiple measures on the[ScaleAxis](T_Spotfire_Dxp_Application_Visuals_ScaleAxis.md)(e.g. multiple columns on the

             Y axis in a line chart).

             Pre-processor syntax is not supported.

             Expressions with pre-processor syntax will be stored as static values, that is, what it evaluates to when set.
## Examples

---
The following example sets the lower expression on the error bar for theMyProfitY axis expression

             in a line chart:
```csharp
lineChart.YAxis.Expression = "Avg([Sales]) as MySales, Avg([Profit]) as MyProfit"; CategoryKey profitKey = new CategoryKey("MyProfit"); lineChart.YAxis.ErrorBars.IndexedLowerExpression[profitKey] = "Avg([Profit Error])";
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ErrorBars Class](T_Spotfire_Dxp_Application_Visuals_ErrorBars.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)