# DataTableCollectionRefresh Method

| DataTableCollectionRefresh Method | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Refreshes the given tables in dependency order.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)