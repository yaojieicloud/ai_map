# DocumentNodeCreatePropertyTNode Method (PropertyName, UndoableCrossReferencePropertyTNode, TNode)

| DocumentNodeCreatePropertyTNode Method (PropertyName, UndoableCrossReferencePropertyTNode, TNode) | Spotfire 15.1 API Reference |
| --- | --- |
Creates an[UndoableCrossReferencePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md)and assigns it to the specifiedfield.

            The[UndoableCrossReferencePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md)will have the specifiedpropertyNameandinitialValue.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)CreateProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)