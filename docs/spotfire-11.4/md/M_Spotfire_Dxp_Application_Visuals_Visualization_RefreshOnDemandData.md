# VisualizationRefreshOnDemandData Method

| VisualizationRefreshOnDemandData Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Refreshes data in data tables that depends on other data and is not automatically updated.

            This includes on-demand data with manual refresh, data functions with update behavior Manual

            and calculations with update behavior Invalidate.

            Only data tables used by this visualization will be included.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[Visualization Class](T_Spotfire_Dxp_Application_Visuals_Visualization.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)[DataTableCollectionRefreshOnDemandData](M_Spotfire_Dxp_Data_DataTableCollection_RefreshOnDemandData.md)[DataTableRefreshOnDemandData](M_Spotfire_Dxp_Data_DataTable_RefreshOnDemandData.md)