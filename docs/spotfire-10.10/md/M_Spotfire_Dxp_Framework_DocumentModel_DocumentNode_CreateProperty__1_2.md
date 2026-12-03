# DocumentNodeCreatePropertyT Method (PropertyName, UndoablePropertyT, T)

| DocumentNodeCreatePropertyT Method (PropertyName, UndoablePropertyT, T) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates an[UndoablePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1.md)and assigns it to the specifiedfield.

            The[UndoablePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1.md)will have the specifiedpropertyNameandinitialValue.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected void CreateProperty<T>( PropertyName propertyName, out UndoableProperty<T> field, T initialValue )
```

##### Parameters
propertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)The[PropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)used by the[UndoablePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1.md).fieldType:[Spotfire.Dxp.Framework.DocumentModelUndoableProperty](T_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1.md)TThe field that the[UndoablePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1.md)will be assigned to. This shall be areadonlyfield.initialValueType:TThe initial value held by the[UndoablePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1.md).
##### Type Parameters
TThe type of the value held by the[UndoablePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1.md).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)CreateProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)