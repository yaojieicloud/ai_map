# DataTableCollectionRefreshOnDemandData Method (Action)

| DataTableCollectionRefreshOnDemandData Method (Action) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Refreshes data that depends on other data and is not automatically updated.

            This includes on-demand data with manual refresh, data functions with update behavior Manual

            and calculations with update behavior Invalidate.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)RefreshOnDemandData Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)[DataTableCollectionReloadAllData](M_Spotfire_Dxp_Data_DataTableCollection_ReloadAllData.md)[DataTableCollectionReloadLinkedData](M_Spotfire_Dxp_Data_DataTableCollection_ReloadLinkedData.md)[DataTableRefreshOnDemandData(Action)](M_Spotfire_Dxp_Data_DataTable_RefreshOnDemandData_1.md)