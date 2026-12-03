# FittingModelCollectionAddForecastHoltWinters Method

| FittingModelCollectionAddForecastHoltWinters Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a Holt Winters forecast with default settings to the collection.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModelCollection Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelCollection.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)