# ForecastHoltWintersFittingModelAllowEmptyValueReplacement Property

| ForecastHoltWintersFittingModelAllowEmptyValueReplacement Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets a value indicating whether this Holt Winters model allows interpolation to replace missing values.

            Setting this to true will mean that an empty value in the time series will be replaced by linear interpolation between

            the values before and after it. If there are multiple empty values in a row then no curve fit is computed.

            Setting this value to false will mean that if empty values are found in the time series, no curve fit is computed.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ForecastHoltWintersFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)