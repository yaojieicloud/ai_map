# PageableListTSetReadOnly Method

| PageableListTSetReadOnly Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Calling this method will turn the list into a read-only collection.

            Any attempt to change the content after this call will throw an exception.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public PageableList<T> SetReadOnly()
```

##### Return Value
Type:[PageableList](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)[T](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)
## Remarks

---
Iteration performance will be better for a read-only list compared to a writable list.
This method is O(1).

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PageableListT Class](T_Spotfire_Dxp_Data_Collections_PageableList_1.md)[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)