# FittingModelCollectionAddForecastHoltWinters Method

| FittingModelCollectionAddForecastHoltWinters Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a Holt Winters forecast with default settings to the collection.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ForecastHoltWintersFittingModel AddForecastHoltWinters()
```

##### Return Value
Type:[ForecastHoltWintersFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel.md)The newly added[ForecastHoltWintersFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel.md).
## Examples

---
The following example shows how to add a ForecastHoltWintersFittingModel to a line chart and to configure it.C#
```csharp
// Add forecast to the linechart var forecast = lineChart.FittingModels.AddForecastHoltWinters(); // Configure forecast forecast.AutomaticFrequency = true; forecast.UseSeasonal = true; forecast.TimePointsAhead = 12; forecast.IndividualFittingModes = IndividualFittingModes.Color | IndividualFittingModes.Trellis; // Change settings for curves forecast.FittedCurve.Color = Color.Blue; forecast.ForecastCurve.LineStyle = LineStyle.Double; forecast.ConfidenceCurve.Visible = false;
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)