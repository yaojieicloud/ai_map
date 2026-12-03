# TagsColumnTagValues Property

| TagsColumnTagValues Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a readonly list of the current tag values defined.

            The order of the tag values defines the sort order of the tags

            column. If the empty string is not part of the collection of tag

            values it will be automatically be added to the end of the list.

            A string in the tag values collection cannot be longer than 150 

            characters.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IList<string> TagValues { get; set; }
```

##### Property Value
Type:IListString
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the column is not a tags column anymore. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[TagsColumn Class](T_Spotfire_Dxp_Data_TagsColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)