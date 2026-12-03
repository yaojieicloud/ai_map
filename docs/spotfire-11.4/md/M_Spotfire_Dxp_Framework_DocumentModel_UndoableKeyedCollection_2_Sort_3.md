# UndoableKeyedCollectionTKey, TNodeSort Method (Int32, Int32, IComparerTNode)

| UndoableKeyedCollectionTKey, TNodeSort Method (Int32, Int32, IComparerTNode) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sorts the elements in a range of collection using the specified comparer.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableKeyedCollectionTKey, TNode Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)Sort Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)