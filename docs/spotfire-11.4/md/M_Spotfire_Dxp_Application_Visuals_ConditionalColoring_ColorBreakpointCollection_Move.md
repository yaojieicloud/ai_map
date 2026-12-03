# ColorBreakpointCollectionMove Method

| ColorBreakpointCollectionMove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Moves the[ColorBreakpoint](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorBreakpoint.md)at the specified index to a new location in the collection.Namespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Move( int fromIndex, int toIndex )
```

##### Parameters
fromIndexType:SystemInt32The zero-based index specifying the location of the item to be moved.toIndexType:SystemInt32The zero-based index specifying the new location of the item.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if one of the indexes is less than zero or is greater than or equal to the number of items in the collection. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ColorBreakpointCollection Class](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorBreakpointCollection.md)[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)