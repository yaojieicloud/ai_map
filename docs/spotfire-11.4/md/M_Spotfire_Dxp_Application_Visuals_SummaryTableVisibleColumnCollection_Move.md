# SummaryTableVisibleColumnCollectionMove Method

| SummaryTableVisibleColumnCollectionMove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Move the item atfromIndextotoIndexwhere both

            indexes are prior to any insertion and removal operations.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[SummaryTableVisibleColumnCollection Class](T_Spotfire_Dxp_Application_Visuals_SummaryTableVisibleColumnCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)