# DataTableCollectionRemove Method (DataTable)

| DataTableCollectionRemove Method (DataTable) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Remove thedataTablefrom the collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Remove Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)