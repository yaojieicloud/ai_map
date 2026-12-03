# ColoringTemplateCollection Class

| ColoringTemplateCollection Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Collection class used to store templates used for coloring in visualizations. In a document, the template collection

            can be accessed at[ColoringTemplates](P_Spotfire_Dxp_Application_Document_ColoringTemplates.md).
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.Visuals.ConditionalColoringColoringTemplateCollectionNamespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public sealed class ColoringTemplateCollection : DocumentNode, IEnumerable<Coloring>, IEnumerable
```

The ColoringTemplateCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_Count.md) | Gets the number of items in the collection. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ItemInt32](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_Item.md) | Gets the Coloring at the given index. |
|   | [ItemString](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_Item_1.md) | Gets the Coloring with the given name. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddCopy(Coloring)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_AddCopy.md) | Adds a copy of the given Coloring. |
|   | [AddCopy(Coloring, String)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_AddCopy_1.md) | Adds a copy of the given Coloring with a new display name. |
|   | [AddFromLibrary](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_AddFromLibrary.md) | Adds the specified color scheme from the library to this ColoringTemplateCollection. |
|   | [AddFromStream](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_AddFromStream.md) | Adds a Coloring to this collection by reading from the given stream. The content of the stream must be a dxpcolor file. |
|   | [AddNew](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_AddNew.md) | Creates a new Coloring and adds it to this collection. |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_Clear.md) | Clears the collection. |
|   | [Contains](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_Contains.md) | Determines whether a Coloring with the given name exists in this collection. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [RemoveAt](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_RemoveAt.md) | Removes the item at the given index. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetValue](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_TryGetValue.md) | Tries to get the Coloring with the specified name, returning true upon success. |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | IEnumerableColoringGetEnumerator | Returns an enumerator that iterates through the collection. |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringTemplateCollection_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through the collection. |
|   | [INodeContextGetAncestorT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetAncestor__1.md) | Implements GetAncestorT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextGetServiceT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetService__1.md) | Implements GetServiceT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextIsDescendantOf](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_IsDescendantOf.md) | Implements IsDescendantOf(DocumentNode).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsBeginAggregatedTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_BeginAggregatedTransaction.md) | Implements BeginAggregatedTransaction.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction.md) | Implements ExecuteInvisibleTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)