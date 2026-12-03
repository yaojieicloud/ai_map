# DataTableCollectionRefreshAll Method

| DataTableCollectionRefreshAll Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Refreshes the all tables in this collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 7.11Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)