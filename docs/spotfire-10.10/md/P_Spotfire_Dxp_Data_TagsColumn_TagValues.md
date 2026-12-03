# TagsColumnTagValues Property

| TagsColumnTagValues Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a readonly list of the current tag values defined.

            The order of the tag values defines the sort order of the tags

            column. If the empty string is not part of the collection of tag

            values it will be automatically be added to the end of the list.

            A string in the tag values collection cannot be longer than 150 

            characters.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[TagsColumn Class](T_Spotfire_Dxp_Data_TagsColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)