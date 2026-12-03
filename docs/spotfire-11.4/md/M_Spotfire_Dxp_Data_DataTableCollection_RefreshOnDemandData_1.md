# DataTableCollectionRefreshOnDemandData Method (Action)

| DataTableCollectionRefreshOnDemandData Method (Action) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Refreshes data that depends on other data and is not automatically updated.

            This includes on-demand data with manual refresh, data functions with update behavior Manual

            and calculations with update behavior Invalidate.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void RefreshOnDemandData( Action callback )
```

##### Parameters
callbackType:SystemActionA callback that will be called after the refresh has finished.
## Remarks

---
This will only refresh data tables where the[NeedsRefresh](P_Spotfire_Dxp_Data_DataTable_NeedsRefresh.md)property is true.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)RefreshOnDemandData Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)[DataTableCollectionReloadAllData](M_Spotfire_Dxp_Data_DataTableCollection_ReloadAllData.md)[DataTableCollectionReloadLinkedData](M_Spotfire_Dxp_Data_DataTableCollection_ReloadLinkedData.md)[DataTableRefreshOnDemandData(Action)](M_Spotfire_Dxp_Data_DataTable_RefreshOnDemandData_1.md)