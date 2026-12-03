# CrossTableTotalsIndexedTotalsCalculationMode Property

| CrossTableTotalsIndexedTotalsCalculationMode Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets the indexed totals calculation mode for an expression.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IndexedTotalsCalculationMode IndexedTotalsCalculationMode { get; }
```

##### Property Value
Type:[IndexedTotalsCalculationMode](T_Spotfire_Dxp_Application_Visuals_IndexedTotalsCalculationMode.md)
## Remarks

---
It is not supported to use an expression with a property as a key in the dictionary.

             To avoid problems with properties in expressions, you can use the 'as' part of the expression as key in the dictionary, see example below.
## Examples

---
The following example sets the totals calculation mode for theMyProfitMeasure axis expression.
```csharp
crossTable.MeasureAxis.Expression = "Avg([Sales]) as MySales, Avg([Profit]) as MyProfit"; CategoryKey profitKey = new CategoryKey("MyProfit"); crossTable.Totals.IndexedTotalsCalculationMode[profitKey] = CrossTableTotals.CalculationMode.SumOfCellValues;
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CrossTableTotals Class](T_Spotfire_Dxp_Application_Visuals_CrossTableTotals.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)