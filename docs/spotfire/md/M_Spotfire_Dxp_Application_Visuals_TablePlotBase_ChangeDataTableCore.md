# TablePlotBaseChangeDataTableCore Method

| TablePlotBaseChangeDataTableCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Performs plot-specific data table change. The default implementation

            just changes the data table, with no other fixup.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected override bool ChangeDataTableCore( DataTable newDataTable )
```

##### Parameters
newDataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The new data table.
##### Return Value
Type:Booleantrueif changing data table succeeded,falseif it did not

            work or was too complicated (in which case a full autoconfigure should be executed).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TablePlotBase Class](T_Spotfire_Dxp_Application_Visuals_TablePlotBase.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)