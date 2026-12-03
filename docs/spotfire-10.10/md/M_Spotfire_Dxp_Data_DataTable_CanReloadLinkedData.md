# DataTableCanReloadLinkedData Method

| DataTableCanReloadLinkedData Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets a value indicating whether the data table can be reloaded using the[ReloadLinkedData](M_Spotfire_Dxp_Data_DataTable_ReloadLinkedData.md)method.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)