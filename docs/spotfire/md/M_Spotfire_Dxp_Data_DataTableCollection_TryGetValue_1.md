# DataTableCollectionTryGetValue Method (String, DataTable)

| DataTableCollectionTryGetValue Method (String, DataTable) | Spotfire 15.1 API Reference |
| --- | --- |
Try to get a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)with a givenname.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetValue( string name, out DataTable dataTable )
```

##### Parameters
nameType:SystemStringThe name of the data table to get.dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The resulting[DataTable](T_Spotfire_Dxp_Data_DataTable.md), or null

            if not found.
##### Return Value
Type:BooleanTrue if the[DataTable](T_Spotfire_Dxp_Data_DataTable.md)with the givennamecould be

            found, false otherwise.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if thenameis null or the empty string. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)TryGetValue Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)