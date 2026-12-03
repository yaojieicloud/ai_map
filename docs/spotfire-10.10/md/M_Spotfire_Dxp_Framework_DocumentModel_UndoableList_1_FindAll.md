# UndoableListTFindAll Method

| UndoableListTFindAll Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Retrieves all the elements that match the conditions defined by the specified predicate.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Collection<T> FindAll( Predicate<T> match )
```

##### Parameters
matchType:SystemPredicate[T](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)The Predicate delegate that defines the conditions of the elements to search for.
##### Return Value
Type:Collection[T](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)A collection with the matches.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[UndoableListT Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)