# VisualizationSupportsTryChangeDataTable Method

| VisualizationSupportsTryChangeDataTable Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Checks whether the visualization supports the TryChangeDataTable mechanism at all.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Visualization Class](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)