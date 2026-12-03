# DataTableCollectionRefreshAll Method

| DataTableCollectionRefreshAll Method | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Refreshes the all tables in this collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use one of the ReloadAllData, ReloadLinkedData or RefreshOnDemandData methods instead.")] public bool RefreshAll()
```

##### Return Value
Type:BooleanTrueif any table was refreshed,falseotherwise. This indicates if

            any tables were in a refreshable state.
## Remarks

---
Since this method keeps track of dependencies to load tables in order it should be used

            instead of[Refresh](M_Spotfire_Dxp_Data_DataTable_Refresh.md)if all the tables need refreshing.
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)