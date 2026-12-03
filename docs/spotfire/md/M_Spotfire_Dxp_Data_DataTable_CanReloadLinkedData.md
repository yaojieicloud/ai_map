# DataTableCanReloadLinkedData Method

| DataTableCanReloadLinkedData Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets a value indicating whether the data table can be reloaded using the[ReloadLinkedData](M_Spotfire_Dxp_Data_DataTable_ReloadLinkedData.md)method.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool CanReloadLinkedData()
```

##### Return Value
Type:BooleanTrue if the data table can be reloaded; false otherwise.
## Remarks

---
Reloading only linked data is not possible for an embedded data table, and might not be possible if the

            data table contains parts that cannot be reloaded, such as clipboard data, or data sources that have been set to

            store their data.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)