# TagsColumn Class

| TagsColumn Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
An instance of this class can be retrieved from a[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)using the[AsT](M_Spotfire_Dxp_Data_DataColumn_As__1.md)method when the column type

            of the[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)is Tags. This class is used for

            modifying the tags column.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataTagsColumnNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class TagsColumn
```

The TagsColumn type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [TagValues](P_Spotfire_Dxp_Data_TagsColumn_TagValues.md) | Gets or sets a readonly list of the current tag values defined. The order of the tag values defines the sort order of the tags column. If the empty string is not part of the collection of tag values it will be automatically be added to the end of the list. A string in the tag values collection cannot be longer than 150 characters. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [Freeze](M_Spotfire_Dxp_Data_TagsColumn_Freeze.md) | Freezes this tag column. After this operation is performed it is not possible anymore to use the column as a tags column anymore. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [RenameTagValue](M_Spotfire_Dxp_Data_TagsColumn_RenameTagValue.md) | Renames a tag value in the list of TagValues. The old tag value has to be part of the TagValues list and may not be the empty string. The new tag values must not be part of the TagValues list and may not be the empty string. The new tag value cannot be longer than 150 characters. |
|   | [Tag](M_Spotfire_Dxp_Data_TagsColumn_Tag.md) | Tag the specified rows with the given value. The row mask has to match current rowcount in the table and the value has to be part of the TagValues list. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)