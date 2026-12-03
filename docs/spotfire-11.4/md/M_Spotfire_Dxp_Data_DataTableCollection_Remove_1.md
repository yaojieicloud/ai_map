# DataTableCollectionRemove Method (String)

| DataTableCollectionRemove Method (String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Remove the[DataTable](T_Spotfire_Dxp_Data_DataTable.md)with the given name from the

            collection.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)Remove Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)