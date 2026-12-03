# DocumentNodeForEachNodeInSubTreeTNode Method

| DocumentNodeForEachNodeInSubTreeTNode Method | Spotfire 15.1 API Reference |
| --- | --- |
Applies the specified action to all nodes of the specified type in the subtree spanned

            from this node, including this node.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ForEachNodeInSubTree<TNode>( Action<TNode> action ) where TNode : class
```

##### Parameters
actionType:SystemActionTNodeThe action to apply.
##### Type Parameters
TNodeThe type of the node.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)