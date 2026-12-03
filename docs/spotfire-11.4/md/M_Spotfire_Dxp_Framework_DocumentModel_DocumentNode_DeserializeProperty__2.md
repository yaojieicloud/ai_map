# DocumentNodeDeserializePropertyTKey, TNode Method (SerializationInfo, StreamingContext, PropertyName, PropertyName, UndoableKeyedCollectionTKey, TNode)

| DocumentNodeDeserializePropertyTKey, TNode Method (SerializationInfo, StreamingContext, PropertyName, PropertyName, UndoableKeyedCollectionTKey, TNode) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Deserializes an[UndoableKeyedCollectionTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)stored ininfowith key given bypropertyName.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected void DeserializeProperty<TKey, TNode>( SerializationInfo info, StreamingContext context, PropertyName propertyName, PropertyName keyPropertyName, out UndoableKeyedCollection<TKey, TNode> field ) where TNode : DocumentNode
```

##### Parameters
infoType:System.Runtime.SerializationSerializationInfoThe SerializationInfo for the document node that owns the property.contextType:System.Runtime.SerializationStreamingContextThe context.propertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)Name of the property.keyPropertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)Name of the key property of the nodes in keyed collection.fieldType:[Spotfire.Dxp.Framework.DocumentModelUndoableKeyedCollection](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)TKey,TNodeThe field that the[UndoableKeyedCollectionTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)will be assigned to. This shall be areadonlyfield.
##### Type Parameters
TKeyTNode
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)DeserializeProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)