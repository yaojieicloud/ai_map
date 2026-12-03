# FittingModelCollectionAddForecastHoltWinters Method

| FittingModelCollectionAddForecastHoltWinters Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a Holt Winters forecast with default settings to the collection.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public ForecastHoltWintersFittingModel AddForecastHoltWinters()
```

##### Return Value
Type:[ForecastHoltWintersFittingModel](T_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel.md)The newly added .
## Examples

---
The following example shows how to add a ForecastHoltWintersFittingModel to a line chart and to configure it.C#
```csharp
// Add forecast to the linechart var forecast = lineChart.FittingModels.AddForecastHoltWinters(); // Configure forecast forecast.AutomaticFrequency = true; forecast.UseSeasonal = true; forecast.TimePointsAhead = 12; forecast.IndividualFittingModes = IndividualFittingModes.Color | IndividualFittingModes.Trellis; // Change settings for curves forecast.FittedCurve.Color = Color.Blue; forecast.ForecastCurve.LineStyle = LineStyle.Double; forecast.ConfidenceCurve.Visible = false;
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)