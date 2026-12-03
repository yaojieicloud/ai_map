# DocumentNodeCreatePropertyTNode Method (PropertyName, UndoableCrossReferencePropertyTNode, TNode)

| DocumentNodeCreatePropertyTNode Method (PropertyName, UndoableCrossReferencePropertyTNode, TNode) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates an[UndoableCrossReferencePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md)and assigns it to the specifiedfield.

            The[UndoableCrossReferencePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md)will have the specifiedpropertyNameandinitialValue.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected void CreateProperty<TNode>( PropertyName propertyName, out UndoableCrossReferenceProperty<TNode> field, TNode initialValue ) where TNode : DocumentNode
```

##### Parameters
propertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)The[PropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)used by the[UndoableCrossReferencePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md).fieldType:[Spotfire.Dxp.Framework.DocumentModelUndoableCrossReferenceProperty](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md)TNodeThe field that the[UndoableCrossReferencePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md)will be assigned to. This shall be areadonlyfield.initialValueType:TNodeThe initial value held by the[UndoableCrossReferencePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md).
##### Type Parameters
TNodeThe type of the value held by the[UndoableCrossReferencePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md).

            This type must derive from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)CreateProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)