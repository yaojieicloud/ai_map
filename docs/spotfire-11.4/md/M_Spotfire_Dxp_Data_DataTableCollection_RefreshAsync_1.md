# DataTableCollectionRefreshAsync Method (IEnumerableDataTable, ActionException)

| DataTableCollectionRefreshAsync Method (IEnumerableDataTable, ActionException) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Refreshes the given tables in dependency order. Tables that have asynchronous refresh

            (i.e. Data On Demand and Data Functions) and tables that depend on them will be refreshed

            in later transactions.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 7.11Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)RefreshAsync Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)