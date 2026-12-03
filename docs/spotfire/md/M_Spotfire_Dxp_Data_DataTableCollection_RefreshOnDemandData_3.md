# DataTableCollectionRefreshOnDemandData Method (IEnumerableDataTable, Action)

| DataTableCollectionRefreshOnDemandData Method (IEnumerableDataTable, Action) | Spotfire 15.1 API Reference |
| --- | --- |
Refreshes data that depends on other data and is not automatically updated.

            This includes on-demand data with manual refresh, data functions with update behavior Manual

            and calculations with update behavior Invalidate.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void RefreshOnDemandData( IEnumerable<DataTable> tables, Action callback )
```

##### Parameters
tablesType:System.Collections.GenericIEnumerable[DataTable](T_Spotfire_Dxp_Data_DataTable.md)The data tables to refresh.callbackType:SystemActionA callback that will be called after the refresh has finished.
## Remarks

---
This will only refresh data tables where the[NeedsRefresh](P_Spotfire_Dxp_Data_DataTable_NeedsRefresh.md)property is true.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)RefreshOnDemandData Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)[DataTableCollectionReloadAllData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_ReloadAllData_1.md)[DataTableCollectionReloadLinkedData(IEnumerableDataTable)](M_Spotfire_Dxp_Data_DataTableCollection_ReloadLinkedData_1.md)[DataTableRefreshOnDemandData(Action)](M_Spotfire_Dxp_Data_DataTable_RefreshOnDemandData_1.md)