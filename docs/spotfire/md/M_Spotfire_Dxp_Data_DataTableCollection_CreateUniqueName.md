# DataTableCollectionCreateUniqueName Method

| DataTableCollectionCreateUniqueName Method | Spotfire 15.1 API Reference |
| --- | --- |
Create a new unique table name from a suggestion. The

            suggested name is used if possible.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public string CreateUniqueName( string tableName )
```

##### Parameters
tableNameType:SystemStringThe suggested table name.
##### Return Value
Type:StringA table name which is unique in the collection.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the suggested name is null or the empty string. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)