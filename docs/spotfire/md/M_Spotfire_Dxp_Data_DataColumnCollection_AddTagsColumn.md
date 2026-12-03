# DataColumnCollectionAddTagsColumn Method

| DataColumnCollectionAddTagsColumn Method | Spotfire 15.1 API Reference |
| --- | --- |
Add a new tags column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)