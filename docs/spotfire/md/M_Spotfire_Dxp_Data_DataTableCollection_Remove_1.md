# DataTableCollectionRemove Method (String)

| DataTableCollectionRemove Method (String) | Spotfire 15.1 API Reference |
| --- | --- |
Remove the[DataTable](T_Spotfire_Dxp_Data_DataTable.md)with the given name from the

            collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Remove( string tableName )
```

##### Parameters
tableNameType:SystemStringThe table name.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown when the data table does not exist in the collection. |
| ArgumentException | Thrown when thetableNameis null or the empty string. |

## Remarks

---
All relations that the table is part of will also be

            removed.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Remove Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)