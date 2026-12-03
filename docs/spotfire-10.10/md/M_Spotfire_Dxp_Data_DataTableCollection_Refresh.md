# DataTableCollectionRefresh Method

| DataTableCollectionRefresh Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Refreshes the given tables in dependency order.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use one of the ReloadAllData, ReloadLinkedData or RefreshOnDemandData methods instead.")] public bool Refresh( IEnumerable<DataTable> tablesToRefresh )
```

##### Parameters
tablesToRefreshType:System.Collections.GenericIEnumerable[DataTable](T_Spotfire_Dxp_Data_DataTable.md)The[DataTable](T_Spotfire_Dxp_Data_DataTable.md)s to refresh
##### Return Value
Type:BooleanTrueif any table was refreshed,Falseotherwise. This indicates if

            any tables were in a refreshable state.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If one of the input tables does not belong to this collection. |

## Remarks

---
Since this method keeps track of dependencies to load tables in order it should be used

            instead of[Refresh](M_Spotfire_Dxp_Data_DataTable_Refresh.md)if more than one table needs refreshing.
## Version Information

---

##### 
Supported in: 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)