# UndoableKeyedCollectionTKey, TNodeSort Method (Int32, Int32, IComparerTNode)

| UndoableKeyedCollectionTKey, TNodeSort Method (Int32, Int32, IComparerTNode) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sorts the elements in a range of collection using the specified comparer.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)Sort Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)