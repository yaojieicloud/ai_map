# IndexedFormatterTItem Property (CategoryKey)

| IndexedFormatterTItem Property (CategoryKey) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the formatting for a category or column.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public T this[ CategoryKey categories ] { get; set; }
```

##### Parameters
categoriesType:[Spotfire.Dxp.Application.VisualsCategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)The expression for a category or column.
##### Return Value
Type:[T](T_Spotfire_Dxp_Application_Visuals_IndexedFormatter_1.md)The formatting for the category or column.
## Examples

---
The following sample shows how to set different decimal digits for different scales

            when using multiple scales in a Line Chart, that is, with YAxis.IndividualScaling true.C#
```csharp
NumberFormatter costFormatter = (NumberFormatter)DataType.Real.CreateFormatter(); NumberFormatter salesFormatter = (NumberFormatter)DataType.Real.CreateFormatter(); leftFormatter.Category = NumberFormatCategory.Number; salesFormatter.Category = NumberFormatCategory.Number; costFormatter.DecimalDigits = 2; salesFormatter.DecimalDigits = 0; lineChart.YAxis.Scale.Formatting.IndexedRealFormatter[new CategoryKey("Sum(Cost)")] = costFormatter; lineChart.YAxis.Scale.Formatting.IndexedRealFormatter[new CategoryKey("Sum(Sales)")] = salesFormatter;
```

## Examples

---
The following sample shows how to set a two-digit US currency

            formatting for Sum(Sales) columns in a Cross Table.C#
```csharp
NumberFormatter formatter = (NumberFormatter)DataType.Real.CreateFormatter(); formatter.Category = NumberFormatCategory.Currency; formatter.DecimalDigits = 2; formatter.CultureInfo = new CultureInfo("en-US"); crossTable.Formatting.IndexedRealFormatter["Sum(Sales)"] = formatter;
```

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[IndexedFormatterT Class](T_Spotfire_Dxp_Application_Visuals_IndexedFormatter_1.md)Item Overload[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)