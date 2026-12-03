# DataTableCollectionTryGetValue Method (String, DataTable)

| DataTableCollectionTryGetValue Method (String, DataTable) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Try to get a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)with a givenname.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)TryGetValue Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)