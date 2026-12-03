# CrossTableTotalsIndexedTotalsCalculationMode Property

| CrossTableTotalsIndexedTotalsCalculationMode Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets the indexed totals calculation mode for an expression.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CrossTableTotals Class](T_Spotfire_Dxp_Application_Visuals_CrossTableTotals.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)