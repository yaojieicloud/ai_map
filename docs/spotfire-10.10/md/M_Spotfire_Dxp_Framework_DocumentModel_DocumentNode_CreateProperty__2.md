# DocumentNodeCreatePropertyTKey, TNode Method (PropertyName, PropertyName, UndoableKeyedCollectionTKey, TNode)

| DocumentNodeCreatePropertyTKey, TNode Method (PropertyName, PropertyName, UndoableKeyedCollectionTKey, TNode) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates an[UndoableKeyedCollectionTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)and assigns it to the specifiedfield.

            The[UndoableKeyedCollectionTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)will have the specifiedpropertyName.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected void CreateProperty<TKey, TNode>( PropertyName propertyName, PropertyName keyPropertyName, out UndoableKeyedCollection<TKey, TNode> field ) where TNode : DocumentNode
```

##### Parameters
propertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)The[PropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)used by the[UndoableKeyedCollectionTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md).keyPropertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)The[PropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)of the property on the values in the[UndoableKeyedCollectionTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)that is used to get the key for each value. This property must be implemented with an UndoableProperty.fieldType:[Spotfire.Dxp.Framework.DocumentModelUndoableKeyedCollection](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)TKey,TNodeThe field that the[UndoableKeyedCollectionTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)will be assigned to. This shall be areadonlyfield.
##### Type Parameters
TKeyThe type of the keyes used by the[UndoableKeyedCollectionTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md).

            This type must implementIComparableTand may not derive from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).TNodeThe type of the values held by the[UndoableKeyedCollectionTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md).

            This type must derive from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)CreateProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)