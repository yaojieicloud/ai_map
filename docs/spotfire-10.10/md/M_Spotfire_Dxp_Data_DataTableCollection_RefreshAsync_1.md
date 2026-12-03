# DataTableCollectionRefreshAsync Method (IEnumerableDataTable, ActionException)

| DataTableCollectionRefreshAsync Method (IEnumerableDataTable, ActionException) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Refreshes the given tables in dependency order. Tables that have asynchronous refresh

            (i.e. Data On Demand and Data Functions) and tables that depend on them will be refreshed

            in later transactions.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)RefreshAsync Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)