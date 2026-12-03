# TablePlotBaseSupportsChangeDataTableByCheckingAxesAndExpressionColumns Method

| TablePlotBaseSupportsChangeDataTableByCheckingAxesAndExpressionColumns Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Plots that use axes and expression columns need to check those, when attempting to switch

            data table. Other plots (such as the table plot) has special columns instead.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TablePlotBase Class](T_Spotfire_Dxp_Application_Visuals_TablePlotBase.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)