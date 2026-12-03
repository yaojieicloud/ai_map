# DataTableIsRefreshable Property

| DataTableIsRefreshable Property | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets a value indicating whether this table is refreshable, that is,

            it supports[Refresh](M_Spotfire_Dxp_Data_DataTable_Refresh.md)calls.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use CanReloadAllData, CanReloadLinkedData or NeedsRefresh instead.")] public virtual bool IsRefreshable { get; }
```

##### Property Value
Type:BooleanReturnstrueif refreshable; otherwise,false.
## Remarks

---
Default isfalse.
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)