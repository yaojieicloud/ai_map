# ForecastHoltWintersFittingModelTimePointsAhead Property

| ForecastHoltWintersFittingModelTimePointsAhead Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the number of time points in the future at which to predict the values of the time series. 

            This is a convenience wrapper of[TimePointsAheadExpression](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_TimePointsAheadExpression.md). If this property is read when the preprocessor expression 

            does not evaluate to a positive integer, -1 is returned.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public int TimePointsAhead { get; set; }
```

##### Property Value
Type:Int32The time points ahead parameter, or -1 if the preprocessor expression is invalid.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ForecastHoltWintersFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)