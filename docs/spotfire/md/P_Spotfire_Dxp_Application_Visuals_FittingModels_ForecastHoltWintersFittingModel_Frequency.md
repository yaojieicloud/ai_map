# ForecastHoltWintersFittingModelFrequency Property

| ForecastHoltWintersFittingModelFrequency Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the frequency (the number of observations per sampling period). For example, monthly data have frequency=12. 

            This must be greater than 1 to fit a seasonal component.This is a convenience wrapper of[FrequencyExpression](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_FrequencyExpression.md). If this property is read when preprocessor expression

            does not evaluate to a positive integer, -1 is returned.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public int Frequency { get; set; }
```

##### Property Value
Type:Int32The frequency parameter, or -1 if the preprocessed expression is invalid.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ForecastHoltWintersFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)