# ContinuousColorEntryCollectionRemoveAt Method

| ContinuousColorEntryCollectionRemoveAt Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the item at the specified index.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void RemoveAt( int index )
```

##### Parameters
indexType:SystemInt32The zero-based index of the element to remove.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | indexis less than zero or is greater than or equal to the number of items in the collection. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ContinuousColorEntryCollection Class](T_Spotfire_Dxp_Application_Visuals_ContinuousColorEntryCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)