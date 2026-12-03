# DocumentNodeSerializePropertyTKey, TNode Method (SerializationInfo, StreamingContext, UndoableKeyedCollectionTKey, TNode)

| DocumentNodeSerializePropertyTKey, TNode Method (SerializationInfo, StreamingContext, UndoableKeyedCollectionTKey, TNode) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Serializes an[UndoableKeyedCollectionTKey, TNode](T_Spotfire_Dxp_Framework_DocumentModel_UndoableKeyedCollection_2.md)storing it ininfowith key given by the property name of thekeyedCollection.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)SerializeProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)