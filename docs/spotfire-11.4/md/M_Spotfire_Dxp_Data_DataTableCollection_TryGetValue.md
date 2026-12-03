# DataTableCollectionTryGetValue Method (Guid, DataTable)

| DataTableCollectionTryGetValue Method (Guid, DataTable) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Try to get a[DataTable](T_Spotfire_Dxp_Data_DataTable.md)with a givenid.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetValue( Guid id, out DataTable dataTable )
```

##### Parameters
idType:SystemGuidThe id of the data table to get.dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The resulting[DataTable](T_Spotfire_Dxp_Data_DataTable.md), or null

            if not found.
##### Return Value
Type:BooleanTrue if the[DataTable](T_Spotfire_Dxp_Data_DataTable.md)with the givenidcould be

            found, false otherwise.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if theidis null or an empty id. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)TryGetValue Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)