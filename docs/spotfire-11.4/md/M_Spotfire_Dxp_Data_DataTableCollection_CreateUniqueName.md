# DataTableCollectionCreateUniqueName Method

| DataTableCollectionCreateUniqueName Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Create a new unique table name from a suggestion. The

            suggested name is used if possible.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableCollection Class](T_Spotfire_Dxp_Data_DataTableCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)