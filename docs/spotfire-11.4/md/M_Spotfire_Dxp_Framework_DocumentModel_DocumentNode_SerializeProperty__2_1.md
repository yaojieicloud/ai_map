# DocumentNodeSerializePropertyTKey, TNode Method (SerializationInfo, StreamingContext, UndoableKeyedCollectionTKey, TNode)

| DocumentNodeSerializePropertyTKey, TNode Method (SerializationInfo, StreamingContext, UndoableKeyedCollectionTKey, TNode) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Serializes an[UndoableKeyedCollectionTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)storing it ininfowith key given by the property name of thekeyedCollection.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)SerializeProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)