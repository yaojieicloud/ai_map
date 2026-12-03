# ForecastHoltWintersFittingModelAllowEmptyValueReplacement Property

| ForecastHoltWintersFittingModelAllowEmptyValueReplacement Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets a value indicating whether this Holt Winters model allows interpolation to replace missing values.

            Setting this to true will mean that an empty value in the time series will be replaced by linear interpolation between

            the values before and after it. If there are multiple empty values in a row then no curve fit is computed.

            Setting this value to false will mean that if empty values are found in the time series, no curve fit is computed.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool AllowEmptyValueReplacement { get; set; }
```

##### Property Value
Type:Booleantrueif empty value replacement is allowed; otherwise,false.
## Remarks

---
Empty values at the start and end of the time series are always trimmed.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ForecastHoltWintersFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)