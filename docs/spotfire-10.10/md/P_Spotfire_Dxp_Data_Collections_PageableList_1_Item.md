# PageableListTItem Property

| PageableListTItem Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the element at the specified index.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public T this[ int index ] { get; set; }
```

##### Parameters
indexType:SystemInt32The zero-based index of the element to get or set.
##### Return Value
Type:[T](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)The element at the specified index.
##### Implements
IListTItemInt32
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the list is read-only or if the list is created with[CanReplaceValue](P_Spotfire_Dxp_Data_Collections_PageableListSettings_CanReplaceValue.md)set tofalse. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)