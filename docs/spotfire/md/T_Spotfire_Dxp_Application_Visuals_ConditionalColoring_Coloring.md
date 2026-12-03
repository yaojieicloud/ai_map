# Coloring Class

| Coloring Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents a color scheme used to color a visualization.

            The Coloring class is a list of[ColorRule](T_Spotfire_Dxp_Application_Visuals_ConditionalColoring_ColorRule.md)s.

            A Coloring will assign colors to values using first its rules, and if none of them match 

            either the[DefaultColor](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_DefaultColor.md)or[EmptyColor](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_EmptyColor.md)will be used.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Spotfire.Dxp.Application.Visuals.ConditionalColoringColoringNamespace:[Spotfire.Dxp.Application.Visuals.ConditionalColoring](N_Spotfire_Dxp_Application_Visuals_ConditionalColoring.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(49, 0)] public sealed class Coloring : DocumentNode, IEnumerable<ColorRule>, IEnumerable
```

The Coloring type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColorByOther](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_ColorByOther.md) | Gets an object that enables coloring by another expression than the default. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_Count.md) | Gets the number of ColorRule instances in this Coloring. |
|   | [DefaultColor](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_DefaultColor.md) | Gets or sets the default color. This color is used for values that are non-empty and are not colored by any ColorRule. |
|   | [DisplayName](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_DisplayName.md) | Gets or sets the display name of this Coloring. |
|   | [EmptyColor](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_EmptyColor.md) | Gets or sets color used for empty values. |
|   | [EvaluatePerColumn](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_EvaluatePerColumn.md) | Gets or sets a value indicating whether this Coloring should be evaluated per column. |
|   | [EvaluatePerTrellis](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_EvaluatePerTrellis.md) | Gets or sets a value indicating whether this Coloring should be evaluated per trellis panel. |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Item](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_Item.md) | Gets the ColorRule at the specified index. |
|   | [SetColorOnText](P_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_SetColorOnText.md) | Gets or sets a value indicating whether to set color on cell text or on cell background. This property is used by tabular visualizations. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddBottomNRule(Int32, Color)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_AddBottomNRule_1.md) | Adds a bottom N rule to the end of the collection. |
|   | [AddBottomNRule(ConditionValue, Color)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_AddBottomNRule.md) | Adds a bottom N rule to the end of the collection. |
|   | [AddCategoricalColorRule](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_AddCategoricalColorRule.md) | Adds a new categorical color rule with default configuration to the end of the collection. |
|   | [AddContinuousColorRule](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_AddContinuousColorRule.md) | Adds a new empty continuous rule to the end of the collection. |
|   | [AddExpressionRule](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_AddExpressionRule.md) | Adds a new expression rule to the end of the collection. |
|   | [AddRangeRule](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_AddRangeRule.md) | Adds a range rule to the end of the collection. |
|   | [AddStringColorRule](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_AddStringColorRule.md) | Adds a string color rule to the end of the collection. |
|   | [AddThresholdColorRule](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_AddThresholdColorRule.md) | Adds a threshold color rule to the end of the collection. |
|   | [AddTopNRule(Int32, Color)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_AddTopNRule_1.md) | Adds a top N rule to the end of the collection. |
|   | [AddTopNRule(ConditionValue, Color)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_AddTopNRule.md) | Adds a top N rule to the end of the collection. |
|   | [Apply(String)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_Apply_1.md) | Applies the template named templateName from the ColoringTemplateCollection to this Coloring. |
|   | [Apply(Coloring)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_Apply.md) | Applies the given Coloring as a template. This will clear the current settings and replace them with the settings from the template. |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_Clear.md) | Clears this collection, removing all ColorRules. |
|   | [Contains](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_Contains.md) | Determines whether the collection contains a specified rule. |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetColorForCategory](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_GetColorForCategory.md) | Gets the categorical color for the given category. The color is taken from the current CategoricalColorRule, or if no such rule is available the DefaultColor of this Coloring is returned. |
|   | [GetEnumerator](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_GetEnumerator.md) | Returns an enumerator that iterates through the ColorRules in this Coloring. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_IndexOf.md) | Determines the index of a specific rule in the collection. |
|   | [Move](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_Move.md) | Moves a rule at the specified index to another location in the collection. |
|   | [Remove](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_Remove.md) | Removes the specified rule from the collection. |
|   | [SaveAs(Stream)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_SaveAs_1.md) | Saves the Coloring to a stream. |
|   | [SaveAs(LibraryItem, String, IEnumerableString)](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_SaveAs.md) | Saves the coloring as a new item in the library. |
|   | [SetColorForCategory](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_SetColorForCategory.md) | Sets a color for the given category in this Coloring. This will be set in a CategoricalColorRule in this collection. If no such rule is available when this methods is run, it will be added. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Application_Visuals_ConditionalColoring_Coloring_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through this collection. |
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