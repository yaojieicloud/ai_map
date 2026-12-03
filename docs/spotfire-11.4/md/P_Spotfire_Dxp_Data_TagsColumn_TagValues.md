# TagsColumnTagValues Property

| TagsColumnTagValues Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a readonly list of the current tag values defined.

            The order of the tag values defines the sort order of the tags

            column. If the empty string is not part of the collection of tag

            values it will be automatically be added to the end of the list.

            A string in the tag values collection cannot be longer than 150 

            characters.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[TagsColumn Class](T_Spotfire_Dxp_Data_TagsColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)