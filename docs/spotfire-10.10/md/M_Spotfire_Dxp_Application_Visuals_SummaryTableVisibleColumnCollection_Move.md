# SummaryTableVisibleColumnCollectionMove Method

| SummaryTableVisibleColumnCollectionMove Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Move the item atfromIndextotoIndexwhere both

            indexes are prior to any insertion and removal operations.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
TheMove(Int32, Int32)method will move the item at positionfromIndexin the collection to positiontoIndex, wheretoIndexis the index  in the original collection where the moved item will be inserted; Move(0, 2)

            with input { A, B, C } will result in { B, C, A } after the move operation. Move(0, 0)

            will leave the collection unchanged. Move(0, 1) will result in { B, A, C }. Move(2, 0) will result in { C, A, B }.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[SummaryTableVisibleColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)