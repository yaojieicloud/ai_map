# DataColumnCollectionAddTagsColumn Method

| DataColumnCollectionAddTagsColumn Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Add a new tags column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnCollection Class](T_Spotfire_Dxp_Data_DataColumnCollection.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)