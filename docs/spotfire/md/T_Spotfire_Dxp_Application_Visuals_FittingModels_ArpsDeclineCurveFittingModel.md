# ArpsDeclineCurveFittingModel Class

| ArpsDeclineCurveFittingModel Class | Spotfire 15.1 API Reference |
| --- | --- |
A model for Arps Decline Curve fitting and forecasting.

            Usually applied to oil-and-gas production rate (Y) vs time (X) data.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.Visuals.FittingModelsFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)Spotfire.Dxp.Application.Visuals.FittingModelsArpsDeclineCurveFittingModelNamespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(71, 0)] public sealed class ArpsDeclineCurveFittingModel : FittingModel
```

The ArpsDeclineCurveFittingModel type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ActiveForecastEndMode](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_ActiveForecastEndMode.md) | Gets or sets the forecast end mode. Determines how the end of the forecast is controlled, either by an economic limit or a specified forecast length. |
|   | [BParameter](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_BParameter.md) | Gets the CurveFitParameter for the decline exponent b. |
|   | [CalculateOnUntransformedValues](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_CalculateOnUntransformedValues.md) | Gets or sets a value indicating whether scale transforms should be applied before fitting or after evaluating the curve. If true the fitted curves will not be affected by the scale transforms. This can be useful for certain fitting models where the fitting algorithm assumes untransformed data, or when the user wants to fit on the original data values regardless of the applied transforms.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [DiParameter](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_DiParameter.md) | Gets the CurveFitParameter for the initial nominal decline rate Di. |
|   | [DLim](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_DLim.md) | Gets the value for the decline limit from the preprocessor expression. Can be null if the expression is invalid. |
|   | [DLimExpression](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_DLimExpression.md) | Gets or sets the preprocessor expression for the decline limit. The model switches from hyperbolic to exponential decline after reaching this limiting value. |
|   | [Enabled](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_Enabled.md) | Gets or sets a value indicating whether this FittingModel is enabled.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | [FittedCurve](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_FittedCurve.md) | Gets the fitted curve. |
|   | [ForecastCurve](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_ForecastCurve.md) | Gets the forecast curve. |
|   | [ForecastTime](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_ForecastTime.md) | Gets the value for the forecast time preprocessor expression. Can be null if the expression is invalid. |
|   | [ForecastTimeExpression](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_ForecastTimeExpression.md) | Gets or sets the preprocessor expression for the forecast time value. |
|   | [IndividualFittingModes](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_IndividualFittingModes.md) | The visualization features to calculate curves for. Features may be combined, which will result in one curve per combination.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [LimitToMarking](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_LimitToMarking.md) | Gets or sets a value indicating whether the fitting model should only include marked data when fitting. When true the active marking from the owning visual will limit the data used to perform the curve fit. Note that for some fitting model that don't use the visualization data, this property has no effect.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | [ManualUpdate](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_ManualUpdate.md) | Gets or sets a value indicating whether to use manual updates.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | [QEcl](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_QEcl.md) | Gets the value for the economic limit of production from the preprocessor expression. Can be null if the expression is invalid. |
|   | [QEclExpression](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_QEclExpression.md) | Gets or sets the preprocessor expression for the economic limit of production used to determine the end of the forecast. |
|   | [QiParameter](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_QiParameter.md) | Gets the CurveFitParameter for the initial production rate qi. |
|   | [StartAtLastBreak](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_StartAtLastBreak.md) | Gets or sets a value indicating whether the fit starts at the last break in production. A break is a time when the production rate is reported as zero. |
|   | [TimeUnit](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_TimeUnit.md) | Gets or sets the time unit. Used to convert datetime to a suitable scaled time value for fitting the model. Only applicable if the X axis expression results in an DateTime. |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [TransitionPoint](P_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_TransitionPoint.md) | Gets the transition point. The point shown when the decline reaches the decline limit and the curve transitions from hyperbolic to exponential decline. |
|   | [TypeId](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_TypeId.md) | Gets the type identifier for this fitting model. The type identifiers for the built-in fitting models are defined in FittingModelTypeIdentifiers.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [ForEachNodeInSubTreeTNode](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_ForEachNodeInSubTree__1.md) | Applies the specified action to all nodes of the specified type in the subtree spanned from this node, including this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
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
|   | [ITransactionsExecuteInvisibleTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteInvisibleTransaction2.md) | Implements ExecuteInvisibleTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction.md) | Implements ExecuteStickyTransaction(Guid, Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteStickyTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteStickyTransaction2.md) | Implements ExecuteStickyTransaction(Guid, Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction.md) | Implements ExecuteTransaction(Executor).(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [ITransactionsExecuteTransaction2](M_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Spotfire_Dxp_Framework_DocumentModel_ITransactions_ExecuteTransaction2.md) | Implements ExecuteTransaction(Executor) for the Action Mods API.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)