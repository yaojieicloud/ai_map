# ColoringCollection Class

| ColoringCollection Class | Spotfire 15.1 API Reference |
| --- | --- |
Manages a set of[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)instances, and mappings

            between[CategoryKey](T_Spotfire_Dxp_Application_Visuals_CategoryKey.md)values and[Coloring](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring.md)instances.[CrossTablePlot](T_Spotfire_Dxp_Application_Visuals_CrossTablePlot.md),[TablePlot](T_Spotfire_Dxp_Application_Visuals_TablePlot.md)and[HeatMap](T_Spotfire_Dxp_Application_Visuals_HeatMap.md)uses a ColoringCollection

            to assign colors.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.Visuals.ConditionalColoringColoringCollectionNamespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(9, 0)] public sealed class ColoringCollection : DocumentNode, IEnumerable<Coloring>, IEnumerable
```

The ColoringCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_Count.md) | Gets the number of items in the collection. |
|   | [DefaultBooleanReference](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_DefaultBooleanReference.md) | Gets or sets the default coloring for Boolean datatypes, the fallback if no mapping exists for an inquiry. When set, the given coloring must be owned by this ColoringCollection. |
|   | [DefaultDateReference](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_DefaultDateReference.md) | Gets or sets the default coloring for date datatypes, the fallback if no mapping exists for an inquiry. When set, the given coloring must be owned by this ColoringCollection. |
|   | [DefaultDateTimeReference](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_DefaultDateTimeReference.md) | Gets or sets the default coloring for date time datatypes, the fallback if no mapping exists for an inquiry. When set, the given coloring must be owned by this ColoringCollection. |
|   | [DefaultNumericReference](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_DefaultNumericReference.md) | Gets or sets the default coloring for numeric datatypes, the fallback if no mapping exists for an inquiry. When set, the given coloring must be owned by this ColoringCollection. |
|   | [DefaultStringReference](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_DefaultStringReference.md) | Gets or sets the default coloring for string datatypes, the fallback if no mapping exists for an inquiry. When set, the given coloring must be owned by this ColoringCollection. |
|   | [DefaultTimeReference](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_DefaultTimeReference.md) | Gets or sets the default coloring for time datatypes, the fallback if no mapping exists for an inquiry. When set, the given coloring must be owned by this ColoringCollection. |
|   | [DefaultTimeSpanReference](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_DefaultTimeSpanReference.md) | Gets or sets the default coloring for TimeSpan datatypes, the fallback if no mapping exists for an inquiry. When set, the given coloring must be owned by this ColoringCollection. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Item](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_Item.md) | Gets the Coloring at the given index. |
|   | [LegendItem](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_LegendItem.md) | Gets the legend item used to display information about this ColoringCollection. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddCopy](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_AddCopy.md) | Adds a copy of the given color rule collection with a new display name. |
|   | [AddMapping](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_AddMapping.md) | Adds a mapping between the specified Coloring instance and the specified CategoryKey value. This means that the specified category will be colored by the specified coloring. |
|   | [AddNew](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_AddNew.md) | Adds a new Coloring instance to this ColoringCollection. |
|   | [AddNew(String)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_AddNew_1.md) | Adds a new Coloring instance to this ColoringCollection. |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_Clear.md) | Clears all Coloring instances and mappings in this ColoringCollection. |
|   | [Contains](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_Contains.md) | Determines whether the given coloring exists in this collection. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetCategories](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_GetCategories.md) | Gets all CategoryKey values that are currently mapped to any Coloring managed by this ColoringCollection. |
|   | [GetCategoriesForColoring](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_GetCategoriesForColoring.md) | Gets the CategoryKey values that are mapped to the specified Coloring, otherwise an empty list. |
|   | [GetColoringForCategory](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_GetColoringForCategory.md) | Gets the Coloring instance that is mapped to the specified CategoryKey value, otherwise the default coloring for the category's data type. If no type can be established for the given category, or if no default has been set, null is returned. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Remove](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_Remove.md) | Removes the specified Coloring instance and any mappings to it. |
|   | [RemoveAt](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_RemoveAt.md) | Removes the item at the given index. |
|   | [RemoveMapping](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_RemoveMapping.md) | Removes the mapping between the specified Coloring instance and the specified CategoryKey value. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | IEnumerableColoringGetEnumerator | Returns an enumerator that iterates through this collection. |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColoringCollection_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through this collection. |
|   | [INodeContextGetAncestorT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetAncestor__1.md) | Implements GetAncestorT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextGetServiceT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetService__1.md) | Implements GetServiceT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextIsDescendantOf](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_IsDescendantOf.md) | Implements IsDescendantOf(DocumentNode).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsBeginAggregatedTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_BeginAggregatedTransaction.md) | Implements BeginAggregatedTransaction.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction.md) | Implements ExecuteInvisibleTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction2.md) | Implements ExecuteInvisibleTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction2.md) | Implements ExecuteStickyTransaction(Guid, Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction2.md) | Implements ExecuteTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.ConditionalColoring Namespace](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)