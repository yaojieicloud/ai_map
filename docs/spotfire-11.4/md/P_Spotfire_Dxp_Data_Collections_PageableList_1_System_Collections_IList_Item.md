# PageableListTIListItem Property

| PageableListTIListItem Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the element at the specified index.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
Object IList.this[ int index ] { get; set; }
```

##### Parameters
indexType:SystemInt32The zero-based index of the element to get or set.
##### Property Value
Type:ObjectThe element at the specified index.
##### Implements
IListItemInt32
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the list is read-only |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)