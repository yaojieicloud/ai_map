# ForecastHoltWintersFittingModelFrequency Property

| ForecastHoltWintersFittingModelFrequency Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the frequency (the number of observations per sampling period). For example, monthly data have frequency=12. 

            This must be greater than 1 to fit a seasonal component.This is a convenience wrapper of[FrequencyExpression](P_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel_FrequencyExpression.md). If this property is read when preprocessor expression

            does not evaluate to a positive integer, -1 is returned.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ForecastHoltWintersFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)