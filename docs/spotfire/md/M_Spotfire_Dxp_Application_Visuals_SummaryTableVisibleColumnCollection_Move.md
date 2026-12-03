# SummaryTableVisibleColumnCollectionMove Method

| SummaryTableVisibleColumnCollectionMove Method | Spotfire 15.1 API Reference |
| --- | --- |
Move the item atfromIndextotoIndexwhere both

            indexes are prior to any insertion and removal operations.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Move( int fromIndex, int toIndex )
```

##### Parameters
fromIndexType:SystemInt32From index.toIndexType:SystemInt32To index.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | fromIndex or toIndex is outside the range of valid indexes, that is, 0 : Count-1. |

## Remarks

---
This method will move the item at positionfromIndexin the collection to positiontoIndex, wheretoIndexis the index  in the original collection where the moved item will be inserted; Move(0, 2)

            with input { A, B, C } will result in { B, C, A } after the move operation. Move(0, 0)

            will leave the collection unchanged. Move(0, 1) will result in { B, A, C }. Move(2, 0) will result in { C, A, B }.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[SummaryTableVisibleColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)