# ReferenceCurveFittingModel Class

| ReferenceCurveFittingModel Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Used to display a reference curve.

            The shape of the curve is defined by an expression. 

            The expression may reference the variablexand column names in the data table

            defined by[DataTableReference](P_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel_DataTableReference.md).
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.Visuals.FittingModelsFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)Spotfire.Dxp.Application.Visuals.FittingModelsReferenceCurveFittingModelNamespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(8, 0)] public sealed class ReferenceCurveFittingModel : FittingModel
```

The ReferenceCurveFittingModel type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [BeginExpression](P_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel_BeginExpression.md) | Gets or sets the expression defining where this reference curve begins. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Curve](P_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel_Curve.md) | Gets the reference curve. |
|   | [DataTableDetailItemsExpression](P_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel_DataTableDetailItemsExpression.md) | Gets or sets an expression specifying which columns in the current data table to make available to labels and tooltips. When this property is set, the curve's ReferenceDetailItemCollectionwill contain items corresponding to the columns specified by the expression. |
|   | [DataTableEnabled](P_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel_DataTableEnabled.md) | Gets a value indicating whether the reference curve model uses a data table for looking up values. |
|   | [DataTableReference](P_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel_DataTableReference.md) | Gets or sets the data table. |
|   | [Enabled](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_Enabled.md) | Gets or sets a value indicating whether this FittingModel is enabled.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | [EndExpression](P_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel_EndExpression.md) | Gets or sets the expression defining where this reference curve ends. |
|   | [Expression](P_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel_Expression.md) | Gets or sets the expression defining this curve. |
|   | [IndividualFittingModes](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_IndividualFittingModes.md) | The visualization features to calculate curves for. Features may be combined, which will result in one curve per combination.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ManualUpdate](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_ManualUpdate.md) | Gets or sets a value indicating whether to use manual updates.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [TypeId](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_TypeId.md) | Gets the type identifier for this fitting model. The type identifiers for the built-in fitting models are defined in FittingModelTypeIdentifiers.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [GetResultsDataSource](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_GetResultsDataSource.md) | Gets the current results as a data source.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [Update](M_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_Update.md) | Forces an update of this fitting model. Only allowed if ManualUpdate is set to true.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [INodeContextGetAncestorT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetAncestor__1.md) | Implements GetAncestorT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextGetServiceT](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_GetService__1.md) | Implements GetServiceT.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [INodeContextIsDescendantOf](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_INodeContext_IsDescendantOf.md) | Implements IsDescendantOf(DocumentNode).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsBeginAggregatedTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_BeginAggregatedTransaction.md) | Implements BeginAggregatedTransaction.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteInvisibleTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction.md) | Implements ExecuteInvisibleTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Remarks

---
This class cannot be inherited. See the[CustomFittingModel](T_Spotfire_Dxp_Application_Extension_CustomFittingModel.md)class for creating custom fitting models.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)