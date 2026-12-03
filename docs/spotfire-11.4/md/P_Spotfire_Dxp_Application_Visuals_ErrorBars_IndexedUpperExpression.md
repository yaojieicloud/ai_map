# ErrorBarsIndexedUpperExpression Property

| ErrorBarsIndexedUpperExpression Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the indexed Upper Expression property.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public IndexedExpression IndexedUpperExpression { get; }
```

##### Property Value
Type:[IndexedExpression](T_Spotfire_Dxp_Application_Visuals_IndexedExpression.md)The indexed Upper Expression property.
## Remarks

---
The indexed upper expression property is used instead of the[UpperExpression](P_Spotfire_Dxp_Application_Visuals_ErrorBars_UpperExpression.md)property when there

             are multiple measures on the[ScaleAxis](T_Spotfire_Dxp_Application_Visuals_ScaleAxis.md)(e.g. multiple columns on the

             Y axis in a line chart).

             Pre-processor syntax is not supported.

             Expressions with pre-processor syntax will be stored as static values, that is, what it evaluates to when set.
## Examples

---
The following example sets the upper expression on the error bar for theMyProfitY axis expression

             in a line chart:
```csharp
lineChart.YAxis.Expression = "Avg([Sales]) as MySales, Avg([Profit]) as MyProfit"; CategoryKey profitKey = new CategoryKey("MyProfit"); lineChart.YAxis.ErrorBars.IndexedUpperExpression[profitKey] = "Avg([Profit Error])";
```

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ErrorBars Class](T_Spotfire_Dxp_Application_Visuals_ErrorBars.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)