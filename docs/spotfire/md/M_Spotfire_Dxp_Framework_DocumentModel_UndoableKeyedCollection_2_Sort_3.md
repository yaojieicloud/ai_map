# UndoableKeyedCollectionTKey, TNodeSort Method (Int32, Int32, IComparerTNode)

| UndoableKeyedCollectionTKey, TNodeSort Method (Int32, Int32, IComparerTNode) | Spotfire 15.1 API Reference |
| --- | --- |
Sorts the elements in a range of collection using the specified comparer.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Sort( int index, int count, IComparer<TNode> comparer )
```

##### Parameters
indexType:SystemInt32The zero-based starting index of the range to sort.countType:SystemInt32The length of the range to sort.comparerType:System.Collections.GenericIComparer[TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)The IComparer implementation to use when comparing elements, 

            or a null reference to use the default comparer Comparer.Default.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)Sort Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)