# VisualizationSupportsTryChangeDataTable Method

| VisualizationSupportsTryChangeDataTable Method | Spotfire 15.1 API Reference |
| --- | --- |
Checks whether the visualization supports the TryChangeDataTable mechanism at all.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual bool SupportsTryChangeDataTable( DataTable newDataTable )
```

##### Parameters
newDataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The data table to change to.
##### Return Value
Type:Booleantrueif TryChangeDataTable is worth trying,falseif we need to bail out.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Visualization Class](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)