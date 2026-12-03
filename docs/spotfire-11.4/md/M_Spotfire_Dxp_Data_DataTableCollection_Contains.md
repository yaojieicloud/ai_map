# DataTableCollectionContains Method (DataTable)

| DataTableCollectionContains Method (DataTable) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Check if thedataTableexists in this collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Contains Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)