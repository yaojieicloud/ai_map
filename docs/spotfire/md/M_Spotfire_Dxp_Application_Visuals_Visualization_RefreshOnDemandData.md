# VisualizationRefreshOnDemandData Method

| VisualizationRefreshOnDemandData Method | Spotfire 15.1 API Reference |
| --- | --- |
Refreshes data in data tables that depends on other data and is not automatically updated.

            This includes on-demand data with manual refresh, data functions with update behavior Manual

            and calculations with update behavior Invalidate.

            Only data tables used by this visualization will be included.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void RefreshOnDemandData()
```

## Remarks

---
This will only refresh the data tables where the[NeedsRefresh](P_Spotfire_Dxp_Data_DataTable_NeedsRefresh.md)property is true.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Visualization Class](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)[DataTableCollectionRefreshOnDemandData](M_Spotfire_Dxp_Data_DataTableCollection_RefreshOnDemandData.md)[DataTableRefreshOnDemandData](M_Spotfire_Dxp_Data_DataTable_RefreshOnDemandData.md)