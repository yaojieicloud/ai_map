# UndoableListTFindAll Method

| UndoableListTFindAll Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Retrieves all the elements that match the conditions defined by the specified predicate.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableListT Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)