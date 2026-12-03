# FittingModelCollection Class

| FittingModelCollection Class | Spotfire 15.1 API Reference |
| --- | --- |
Collection of FittingModels. Contains methods to add and remove FittingModels and Curves.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Framework.DocumentModelDocumentNodeListBase](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md)[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)Spotfire.Dxp.Application.Visuals.FittingModelsFittingModelCollectionNamespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(17, 0)] public sealed class FittingModelCollection : DocumentNodeListBase<FittingModel>
```

The FittingModelCollection type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Count](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_Count.md) | Gets the number of elements contained in this instance.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Item](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_Item.md) | Gets the element at the specified index.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [LabelFont](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_LabelFont.md) | Obsolete.Gets or sets the label font for lines and curves. |
|   | [LabelFontMetadata](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_LabelFontMetadata.md) | Gets or sets the label font metadata for lines and curves. |
|   | [LegendItem](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_LegendItem.md) | Gets the legend item. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddColumnValuesLine](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_AddColumnValuesLine.md) | Adds a line or multiline. The points of the line are defined from the values of a pair of columns. |
|   | [AddCurve(String)](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_AddCurve_1.md) | Adds a curve. The curve is defined by the specified expression, for example "5.0*sin(x) + 2.5". |
|   | [AddCurve(DataTable, String)](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_AddCurve.md) | Adds a curve. The curve is defined by the specified expression, for example "a + b*x", where a and b are columns in the specified data table. |
|   | [AddForecastHoltWinters](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_AddForecastHoltWinters.md) | Adds a Holt Winters forecast with default settings to the collection. |
|   | [AddHorizontalLine(String)](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_AddHorizontalLine_1.md) | Adds a horizontal reference line. The position of the line is defined by the specified expression, for example "Avg(y)" or "1000.0". |
|   | [AddHorizontalLine(DataTable, String)](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_AddHorizontalLine.md) | Adds a horizontal reference line. The position of the line is defined by the expression, for example "Avg(y)". The expression is evaluated using the columns in the specified data table. |
|   | [AddNew(Type)](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_AddNew_1.md) | Adds a new fitting model of the specified type. |
|   | [AddNew(TypeIdentifier)](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_AddNew.md) | Adds a new fitting model. The type identifiers for the built-in fitting models are defined in FittingModelTypeIdentifiers. |
|   | [AddNewT](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_AddNew__1.md) | Adds a new fitting model of the specified type. |
|   | [AddStraightLineFit](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_AddStraightLineFit.md) | Adds a straight line that minimizes the sum-of-squares of the y-distances between the data and the line. |
|   | [AddVerticalLine(String)](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_AddVerticalLine_1.md) | Adds a vertical reference line. The position of the line is defined by the expression, for example "Avg(x)" or "1000.0". |
|   | [AddVerticalLine(DataTable, String)](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_AddVerticalLine.md) | Adds a vertical reference line. The position of the line is defined by the expression which is evaluated using the columns in the specified data table. |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_Clear.md) | Removes all fitting models from this collection. |
|   | [Contains](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_Contains.md) | Determines whether the specified value is in this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [GetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_GetEnumerator.md) | Returns an enumerator that iterates through this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [IndexOf](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_IndexOf.md) | Searches for the specified value and returns the zero-based index of the first occurrence within this collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | [Remove](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_Remove.md) | Removes the specified fitting model from this collection. |
|   | [ToArray](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_ToArray.md) | Copies the elements of the collection to a new array.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1_System_Collections_IEnumerable_GetEnumerator.md) | Returns an enumerator that iterates through a collection.(Inherited from[DocumentNodeListBaseT](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeListBase_1.md).) |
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
[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)