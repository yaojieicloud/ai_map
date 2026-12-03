# DataColumnCollectionCreateUniqueName Method

| DataColumnCollectionCreateUniqueName Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Create a new unique column name from a suggestion. The

            suggested name is used if possible.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public string CreateUniqueName( string columnName )
```

##### Parameters
columnNameType:SystemStringThe suggested column name.
##### Return Value
Type:StringA column name which is unique in the collection.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if the suggested name is null or the empty string. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)