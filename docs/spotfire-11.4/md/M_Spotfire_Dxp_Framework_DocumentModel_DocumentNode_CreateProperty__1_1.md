# DocumentNodeCreatePropertyT Method (PropertyName, UndoableListT)

| DocumentNodeCreatePropertyT Method (PropertyName, UndoableListT) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates an[UndoableListT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)and assigns it to the specifiedfield.

            The[UndoableListT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)will have the specifiedpropertyName.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected void CreateProperty<T>( PropertyName propertyName, out UndoableList<T> field )
```

##### Parameters
propertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)The[PropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)used by the[UndoableListT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md).fieldType:[Spotfire.Dxp.Framework.DocumentModelUndoableList](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)TThe field that the[UndoableListT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)will be assigned to. This shall be areadonlyfield.
##### Type Parameters
TThe type of the values held by the[UndoableListT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md).
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)CreateProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)