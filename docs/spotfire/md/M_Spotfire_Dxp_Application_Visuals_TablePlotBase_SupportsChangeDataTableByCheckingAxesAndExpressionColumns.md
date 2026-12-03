# TablePlotBaseSupportsChangeDataTableByCheckingAxesAndExpressionColumns Method

| TablePlotBaseSupportsChangeDataTableByCheckingAxesAndExpressionColumns Method | Spotfire 15.1 API Reference |
| --- | --- |
Plots that use axes and expression columns need to check those, when attempting to switch

            data table. Other plots (such as the table plot) has special columns instead.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected override bool SupportsChangeDataTableByCheckingAxesAndExpressionColumns( DataTable newDataTable )
```

##### Parameters
newDataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The new data table.
##### Return Value
Type:Booleantrueif changing data table is supported even when no axes or expression

            columns are matching,falseotherwise.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TablePlotBase Class](T_Spotfire_Dxp_Application_Visuals_TablePlotBase.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)