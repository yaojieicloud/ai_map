# DataTableCollectionRemove Method (DataTable)

| DataTableCollectionRemove Method (DataTable) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Remove thedataTablefrom the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Remove( DataTable dataTable )
```

##### Parameters
dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The data table to remove.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown when thedataTableis null or does not exist in the collection. |

## Remarks

---
All relations that the table is part of will also be

            removed.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Remove Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)