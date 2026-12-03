# UndoableListTFind Method

| UndoableListTFind Method | Spotfire 15.1 API Reference |
| --- | --- |
Searches for an element that matches the conditions defined 

            by the specified predicate, and returns the first occurrence within the entire List.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public T Find( Predicate<T> match )
```

##### Parameters
matchType:SystemPredicate[T](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)The Predicate delegate that defines the conditions of the element to search for.
##### Return Value
Type:[T](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)The first element that matches the search.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[UndoableListT Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)