# DataTableIsRefreshableByNeed Property

| DataTableIsRefreshableByNeed Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a value indicating whether this table is refreshable by need, that is,

            it supports[RefreshOnDemandData](M_Spotfire_Dxp_Data_DataTable_RefreshOnDemandData.md)calls and uses the[NeedsRefresh](P_Spotfire_Dxp_Data_DataTable_NeedsRefresh.md)property to indicate if refresh is needed.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public virtual bool IsRefreshableByNeed { get; }
```

##### Property Value
Type:BooleanReturnstrueif refreshable by need; otherwise,false.
## Remarks

---
Default isfalse.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)