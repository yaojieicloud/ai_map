# TablePlotBaseChangeDataTableCore Method

| TablePlotBaseChangeDataTableCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Performs plot-specific data table change. The default implementation

            just changes the data table, with no other fixup.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TablePlotBase Class](T_Spotfire_Dxp_Application_Visuals_TablePlotBase.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)