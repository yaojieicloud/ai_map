# DataTableIsRefreshable Property

| DataTableIsRefreshable Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets a value indicating whether this table is refreshable, that is,

            it supports[Refresh](M_Spotfire_Dxp_Data_DataTable_Refresh.md)calls.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 7.11Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)