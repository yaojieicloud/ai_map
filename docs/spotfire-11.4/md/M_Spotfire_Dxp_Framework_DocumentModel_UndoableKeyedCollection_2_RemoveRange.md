# UndoableKeyedCollectionTKey, TNodeRemoveRange Method

| UndoableKeyedCollectionTKey, TNodeRemoveRange Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removecountelements starting at positionindex. Ifcountis zero, no

            elements are removed and no event is raised.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)