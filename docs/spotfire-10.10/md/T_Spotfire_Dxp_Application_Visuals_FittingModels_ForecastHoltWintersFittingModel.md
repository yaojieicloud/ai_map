# ForecastHoltWintersFittingModel Class

| ForecastHoltWintersFittingModel Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A model contining the parameters for a Holt-Winters forecast. Usually applied to time series data,

            but it can be used with any discrete set of repeated measurements.
## Inheritance Hierarchy

---
SystemObjectNode[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)[Spotfire.Dxp.Application.Visuals.FittingModelsFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)Spotfire.Dxp.Application.Visuals.FittingModelsForecastHoltWintersFittingModelNamespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(13, 0)] public sealed class ForecastHoltWintersFittingModel : FittingModel
```

The ForecastHoltWintersFittingModel type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [AllowEmptyValueReplacement](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_AllowEmptyValueReplacement.md) | Gets or sets a value indicating whether this Holt Winters model allows interpolation to replace missing values. Setting this to true will mean that an empty value in the time series will be replaced by linear interpolation between the values before and after it. If there are multiple empty values in a row then no curve fit is computed. Setting this value to false will mean that if empty values are found in the time series, no curve fit is computed. |
|   | [AutomaticFrequency](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_AutomaticFrequency.md) | Gets or sets a value indicating whether the frequency parameter is deduced from the visualization. |
|   | [ConfidenceCurve](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_ConfidenceCurve.md) | Gets the confidence curve. |
|   | [ConfidenceLevel](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_ConfidenceLevel.md) | Gets or sets the confidence level for the prediction intervals. Must be within the half-open unit interval [0, 1), but is typically close to 1. |
|   | [Context](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Context.md) | Gets the context of this node.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Enabled](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_Enabled.md) | Gets or sets a value indicating whether this FittingModel is enabled.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | [FittedCurve](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_FittedCurve.md) | Gets the fitted curve. |
|   | [ForecastCurve](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_ForecastCurve.md) | Gets the forecast curve. |
|   | [Frequency](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_Frequency.md) | Gets or sets the frequency (the number of observations per sampling period). For example, monthly data have frequency=12. This must be greater than 1 to fit a seasonal component. This is a convenience wrapper of FrequencyExpression. If this property is read when preprocessor expression does not evaluate to a positive integer, -1 is returned. |
|   | [FrequencyExpression](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_FrequencyExpression.md) | Gets or sets the frequency expression (the number of observations per sampling period). For example, monthly data have frequency=12. This string is preprocessed and should evaluate to a positive integer. This must be greater than 1 to fit a seasonal component. |
|   | [IndividualFittingModes](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_IndividualFittingModes.md) | The visualization features to calculate curves for. Features may be combined, which will result in one curve per combination.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | [IsAttached](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_IsAttached.md) | Gets a value indicating whether this node is attached.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Level](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_Level.md) | Gets or sets the level (alpha) parameter of Holt-Winters specifying how to smooth the level component. Must be within the half-open unit interval (0, 1]. A small value means that older values in x are weighted more heavily. Values near 1.0 mean that the latest value has more weight. NULL means that the HoltWinters function should find the optimal value of alpha. |
|   | [ManualUpdate](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_ManualUpdate.md) | Gets or sets a value indicating whether to use manual updates.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | [Seasonal](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_Seasonal.md) | Gets or sets the seasonal (gamma) parameter of Holt-Winters specifying how to smooth the seasonal component. Must be within the unit interval [0, 1]. A small value means that older values in x are weighted more heavily. Values near 1.0 mean that the latest value has more weight. NULL means that the HoltWinters function should find the optimal value of gamma. |
|   | [SeasonalModelType](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_SeasonalModelType.md) | Gets or sets the seasonal parameter. |
|   | [TimePointsAhead](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_TimePointsAhead.md) | Gets or sets the number of time points in the future at which to predict the values of the time series. This is a convenience wrapper of TimePointsAheadExpression. If this property is read when the preprocessor expression does not evaluate to a positive integer, -1 is returned. |
|   | [TimePointsAheadExpression](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_TimePointsAheadExpression.md) | Gets or sets the number of time points in the future at which to predict the values of the time series |
|   | [Transactions](P_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_Transactions.md) | Gets a collection of methods for executing transactions on the document.(Inherited from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).) |
|   | [Trend](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_Trend.md) | Gets or sets the trend (beta) parameter of Holt-Winters specifying how to smooth the trend component. Must be within the unit interval [0, 1]. A small value means that older values in x are weighted more heavily. Values near 1.0 mean that the latest value has more weight. NULL means that the HoltWinters function should find the optimal value of beta. |
|   | [TypeId](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_TypeId.md) | Gets the type identifier for this fitting model. The type identifiers for the built-in fitting models are defined in FittingModelTypeIdentifiers.(Inherited from[FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md).) |
|   | [UseSeasonal](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_UseSeasonal.md) | Gets or sets a value indicating whether the seasonal component should be included or not. |
|   | [UseTrend](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_UseTrend.md) | Gets or sets a value indicating whether the trend component should be included or not. |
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