# UndoableListTSort Method (Int32, Int32, IComparerT)

| UndoableListTSort Method (Int32, Int32, IComparerT) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sorts the elements in a range of this[UndoableListT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)using the specified comparer.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Sort( int index, int count, IComparer<T> comparer )
```

##### Parameters
indexType:SystemInt32The zero-based starting index of the range to sort.countType:SystemInt32The length of the range to sort.comparerType:System.Collections.GenericIComparer[T](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)The IComparer implementation to use when comparing elements, 

            or a null reference to use the default comparer Comparer.Default.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableListT Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)Sort Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)