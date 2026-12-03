# Spotfire.Dxp.Application.Visuals.FittingModels Namespace

| Spotfire.Dxp.Application.Visuals.FittingModels Namespace | Spotfire 15.1 API Reference |
| --- | --- |
TheSpotfire.Dxp.Application.Visuals.FittingModelsnamespace contains classes used to add reference curves and lines to visualizations.
The various fitting models are used to control how the curves and lines are fitted to the visualization data.

## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [ArpsDeclineCurveFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel.md) | A model for Arps Decline Curve fitting and forecasting. Usually applied to oil-and-gas production rate (Y) vs time (X) data. |
|   | [ArpsDeclineCurveFittingModelPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_PropertyNames.md) | Contains property name constants for the public properties of ArpsDeclineCurveFittingModel. |
|   | [ColumnValuesLine](T_Spotfire_Dxp_Application_Visuals_FittingModels_ColumnValuesLine.md) | Represents a computer of multilines from a pair of data columns. |
|   | [ColumnValuesLinePropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_ColumnValuesLine_PropertyNames.md) | Property names for the ColumnValuesLine class. |
|   | [CurveFitParameter](T_Spotfire_Dxp_Application_Visuals_FittingModels_CurveFitParameter.md) | Reusable, curve-agnostic document node representing a single fit parameter with a selectable CurveFitParameterMode and three editable expressions (fixed value, lower bound, upper bound). |
|   | [CurveFitParameterPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_CurveFitParameter_PropertyNames.md) | Contains property name constants for the public properties of CurveFitParameter. |
|   | [ExponentialFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ExponentialFittingModel.md) | The exponential fitting model defines an exponential curve that minimizes the sum-of-squares of the y-distances between the data and the curve. |
|   | [ExponentialFittingModelPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_ExponentialFittingModel_PropertyNames.md) | Contains property name constants for the public properties of ExponentialFittingModel. |
|   | [FittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md) | Abstract base class for fitting models. See the CustomFittingModel class for creating custom fitting models. |
|   | [FittingModelPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_PropertyNames.md) | Contains property name constants for the public properties of FittingModel. |
|   | [FittingModelCollection](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md) | Collection of FittingModels. Contains methods to add and remove FittingModels and Curves. |
|   | [FittingModelCollectionPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection_PropertyNames.md) | The property names for FittingModelCollection. |
|   | [FittingModelConfigurator](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md) | Provides methods for configuring the fitting model during the ConfigureModelCore(FittingModelConfigurator). |
|   | [FittingModelData](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelData.md) | Handles the values to which a curve should be fitted by a FittingModel. |
|   | [FittingModelLayer](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelLayer.md) | Represent a layer for a fittingModel. Is used to enable reordering of fittingModels relative reference layers. |
|   | [FittingModelOutput](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelOutput.md) | Handles results and errors from a fitting operation on a FittingModel. |
|   | [FittingModelTypeIdentifiers](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelTypeIdentifiers.md) | Defines the type identifiers for built-in fitting models. |
|   | [ForecastHoltWintersFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel.md) | A model contining the parameters for a Holt-Winters forecast. Usually applied to time series data, but it can be used with any discrete set of repeated measurements. |
|   | [ForecastHoltWintersFittingModelPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_PropertyNames.md) | Contains property name constants for the public properties of ForecastHoltWintersFittingModel. |
|   | [GaussianFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_GaussianFittingModel.md) | Represents a Gausssian fitting model that defines a Gaussian curve that minimizes the sum-of-squares of the y-distances between the data and the curve. |
|   | [GaussianFittingModelPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_GaussianFittingModel_PropertyNames.md) | Contains property name constants for the public properties of GaussianFittingModel. |
|   | [LogarithmicFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_LogarithmicFittingModel.md) | The logarithmic fitting model defines a logarithmic curve that minimizes the sum-of-squares of the y-distances between the data and the curve. |
|   | [LogarithmicFittingModelPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_LogarithmicFittingModel_PropertyNames.md) | Contains property name constants for the public properties of LogarithmicFittingModel. |
|   | [LogisticRegressionFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_LogisticRegressionFittingModel.md) | The logistic regression fitting model defines a logistic regression curve that minimizes the sum-of-squares of the y-distances between the data and the curve. |
|   | [LogisticRegressionFittingModelPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_LogisticRegressionFittingModel_PropertyNames.md) | Contains property name constants for the public properties of LogisticRegressionFittingModel. |
|   | [PolynomialFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_PolynomialFittingModel.md) | The polynomial fitting model defines a polynomial curve that minimizes the sum-of-squares of the y-distances between the data and the curve. |
|   | [PolynomialFittingModelPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_PolynomialFittingModel_PropertyNames.md) | Contains property name constants for the public properties of PolynomialFittingModel. |
|   | [PowerFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_PowerFittingModel.md) | The power fitting model defines a power curve that minimizes the sum-of-squares of the y-distances between the data and the curve. |
|   | [PowerFittingModelPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_PowerFittingModel_PropertyNames.md) | Contains property name constants for the public properties of PowerFittingModel. |
|   | [Q1Q3LineFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_Q1Q3LineFittingModel.md) | A model for a Q1-Q3 line. |
|   | [ReferenceCurve](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurve.md) | A reference curve is used to visualize the results from a fitting model. There are expressions defining the shape of the curve and where it begins and ends. The expressions may reference the result variables defined by the fitting model. |
|   | [ReferenceCurvePropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurve_PropertyNames.md) | Contains property name constants for the public properties of ReferenceCurve. |
|   | [ReferenceCurveFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel.md) | Used to display a reference curve. The shape of the curve is defined by an expression. The expression may reference the variable x and column names in the data table defined by DataTableReference. |
|   | [ReferenceCurveFittingModelPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceCurveFittingModel_PropertyNames.md) | Contains property name constants for the public properties of ReferenceCurveFittingModel. |
|   | [ReferenceDetailItem](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceDetailItem.md) | Represents reference item details shown in tooltips or labels. |
|   | [ReferenceDetailItemPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceDetailItem_PropertyNames.md) | Contains property name constants for the public properties of ReferenceDetailItem. |
|   | [ReferenceDetailItemCollection](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceDetailItemCollection.md) | A collection of ReferenceDetailItem shown in tooltips or labels. |
|   | [ReferenceLineFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceLineFittingModel.md) | Represents a horizontal or vertical reference line. |
|   | [ReferenceLineFittingModelPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferenceLineFittingModel_PropertyNames.md) | Contains property name constants for the public properties of ReferenceLineFittingModel. |
|   | [ReferencePoint](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferencePoint.md) | A reference point is used to visualize the results from a fitting model. There are expressions defining the X and Y position of the point. The expressions may reference the result variables defined by the fitting model. |
|   | [ReferencePointPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_ReferencePoint_PropertyNames.md) | Contains property name constants for the public properties of ReferencePoint. |
|   | [ResultValue](T_Spotfire_Dxp_Application_Visuals_FittingModels_ResultValue.md) | Represents a result value for a result variable in a fitting operation. |
|   | [StraightLineFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_StraightLineFittingModel.md) | The straight line fitting model defines a straight line that minimizes the sum-of-squares of the y-distances between the data and the line. |
|   | [StraightLineFittingModelPropertyNames](T_Spotfire_Dxp_Application_Visuals_FittingModels_StraightLineFittingModel_PropertyNames.md) | Contains property name constants for the public properties of StraightLineFittingModel. |

## Enumerations

---

|   | Enumeration | Description |
| --- | --- | --- |
|   | [ArpsDeclineCurveFittingModelForecastEndMode](T_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsDeclineCurveFittingModel_ForecastEndMode.md) | Determines how the end of the forecast is controlled. |
|   | [ArpsTimeUnit](T_Spotfire_Dxp_Application_Visuals_FittingModels_ArpsTimeUnit.md) | Specifies the time unit used in the Arps decline curve. |
|   | [CurveFitParameterMode](T_Spotfire_Dxp_Application_Visuals_FittingModels_CurveFitParameterMode.md) | The currently selected mode for a CurveFitParameter. |
|   | [HoltWintersSeasonalModelType](T_Spotfire_Dxp_Application_Visuals_FittingModels_HoltWintersSeasonalModelType.md) | HoltWintersModelType lists the available options for the SeasonalModelType parameter for ForecastHoltWintersFittingModel. |
|   | [IndividualFittingModes](T_Spotfire_Dxp_Application_Visuals_FittingModels_IndividualFittingModes.md) | The visualization features to calculate curves for. Features may be combined, which will result in one curve per combination. |
|   | [VariableAxis](T_Spotfire_Dxp_Application_Visuals_FittingModels_VariableAxis.md) | Defines the axis that a result is connected to. |
