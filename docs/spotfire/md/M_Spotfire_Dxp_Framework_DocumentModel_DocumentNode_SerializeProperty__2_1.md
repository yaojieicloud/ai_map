# DocumentNodeSerializePropertyTKey, TNode Method (SerializationInfo, StreamingContext, UndoableKeyedCollectionTKey, TNode)

| DocumentNodeSerializePropertyTKey, TNode Method (SerializationInfo, StreamingContext, UndoableKeyedCollectionTKey, TNode) | Spotfire 15.1 API Reference |
| --- | --- |
Serializes an[UndoableKeyedCollectionTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)storing it ininfowith key given by the property name of thekeyedCollection.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected void SerializeProperty<TKey, TNode>( SerializationInfo info, StreamingContext context, UndoableKeyedCollection<TKey, TNode> keyedCollection ) where TNode : DocumentNode
```

##### Parameters
infoType:System.Runtime.SerializationSerializationInfoThe SerializationInfo for the document node that owns the keyedCollection.contextType:System.Runtime.SerializationStreamingContextThe context.keyedCollectionType:[Spotfire.Dxp.Framework.DocumentModelUndoableKeyedCollection](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)TKey,TNodeThe keyed collection that shall be serialized.
##### Type Parameters
TKeyTNode
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)SerializeProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)