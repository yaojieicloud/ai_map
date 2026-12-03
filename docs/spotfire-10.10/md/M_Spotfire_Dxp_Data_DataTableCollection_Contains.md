# DataTableCollectionContains Method (DataTable)

| DataTableCollectionContains Method (DataTable) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Check if thedataTableexists in this collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool Contains( DataTable dataTable )
```

##### Parameters
dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The data table to search for.
##### Return Value
Type:BooleanTrue if thedataTableexists in the collection, false

            otherwise.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if thedataTableis null. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Contains Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)