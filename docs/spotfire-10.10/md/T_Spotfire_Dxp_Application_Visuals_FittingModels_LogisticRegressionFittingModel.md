# LogisticRegressionFittingModel Class

| LogisticRegressionFittingModel Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
The logistic regression fitting model defines a logistic regression curve that minimizes the sum-of-squares of the

            y-distances between the data and the curve.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.Visuals.FittingModelsFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)Spotfire.Dxp.Application.Visuals.FittingModelsLogisticRegressionFittingModelNamespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] public sealed class LogisticRegressionFittingModel : FittingModel
```

The LogisticRegressionFittingModel type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AssumedXTransformType](P_Spotfire_Dxp_Application_Visuals_FittingModels_LogisticRegressionFittingModel_AssumedXTransformType.md) | Gets or sets the assumed transformation on the x-axis. This will affect the expression on the reference curve. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Curve](P_Spotfire_Dxp_Application_Visuals_FittingModels_LogisticRegressionFittingModel_Curve.md) | Gets the logistic regression curve. |
|   | [Enabled](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_Enabled.md) | Gets or sets a value indicating whether this FittingModel is enabled.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | [FixedMax](P_Spotfire_Dxp_Application_Visuals_FittingModels_LogisticRegressionFittingModel_FixedMax.md) | Gets or sets the fixed max. |
|   | [FixedMin](P_Spotfire_Dxp_Application_Visuals_FittingModels_LogisticRegressionFittingModel_FixedMin.md) | Gets or sets the fixed min. |
|   | [HasFixedMax](P_Spotfire_Dxp_Application_Visuals_FittingModels_LogisticRegressionFittingModel_HasFixedMax.md) | Gets or sets whether fixed max should be used. |
|   | [HasFixedMin](P_Spotfire_Dxp_Application_Visuals_FittingModels_LogisticRegressionFittingModel_HasFixedMin.md) | Gets or sets whether fixed min should be used. |
|   | [IndividualFittingModes](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_IndividualFittingModes.md) | The visualization features to calculate curves for. Features may be combined, which will result in one curve per combination.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | [InflectionPoint](P_Spotfire_Dxp_Application_Visuals_FittingModels_LogisticRegressionFittingModel_InflectionPoint.md) | Gets the inflection point. |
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