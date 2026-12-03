# ContinuousColorEntryCollectionRemoveAt Method

| ContinuousColorEntryCollectionRemoveAt Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the item at the specified index.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ContinuousColorEntryCollection Class](T_Spotfire_Dxp_Application_Visuals_ContinuousColorEntryCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)