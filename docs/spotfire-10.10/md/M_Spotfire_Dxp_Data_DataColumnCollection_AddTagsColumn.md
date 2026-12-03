# DataColumnCollectionAddTagsColumn Method

| DataColumnCollectionAddTagsColumn Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Add a new tags column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public DataColumn AddTagsColumn( string name, IList<string> tagValues )
```

##### Parameters
nameType:SystemStringThe name of the new tags column.tagValuesType:System.Collections.GenericIListStringThe initial list of tag values. The list

            cannot contain duplicates and if the empty string is not part of

            the list it will be added to the end. A string in the tag values

            collection cannot be longer than 150 characters.
##### Return Value
Type:[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The added tags column.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| NameArgumentException | Thrown if the name of the column is not valid or already exists in the collection. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)