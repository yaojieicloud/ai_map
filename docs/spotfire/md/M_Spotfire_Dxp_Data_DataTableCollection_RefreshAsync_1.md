# DataTableCollectionRefreshAsync Method (IEnumerableDataTable, ActionException)

| DataTableCollectionRefreshAsync Method (IEnumerableDataTable, ActionException) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Refreshes the given tables in dependency order. Tables that have asynchronous refresh

            (i.e. Data On Demand and Data Functions) and tables that depend on them will be refreshed

            in later transactions.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use one of the ReloadAllData, ReloadLinkedData or RefreshOnDemandData methods instead.")] public void RefreshAsync( IEnumerable<DataTable> tablesToRefresh, Action<Exception> callback )
```

##### Parameters
tablesToRefreshType:System.Collections.GenericIEnumerable[DataTable](T_Spotfire_Dxp_Data_DataTable.md)The[DataTables](T_Spotfire_Dxp_Data_DataTable.md)to refresh.callbackType:SystemActionExceptionCallback that's called when refreshing has completed or failed.

            In case of failure, an exception will be passed to the callback.
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)RefreshAsync Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)