# UndoableKeyedCollectionTKey, TNodeRemoveRange Method

| UndoableKeyedCollectionTKey, TNodeRemoveRange Method | Spotfire 15.1 API Reference |
| --- | --- |
Removecountelements starting at positionindex. Ifcountis zero, no

            elements are removed and no event is raised.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void RemoveRange( int index, int count )
```

##### Parameters
indexType:SystemInt32countType:SystemInt32
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If the range described by the arguments is at least partly outside range. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)