# ForecastHoltWintersFittingModelSeasonal Property

| ForecastHoltWintersFittingModelSeasonal Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the seasonal (gamma) parameter of Holt-Winters specifying how to smooth the seasonal component. 

            Must be within the unit interval [0, 1]. A small value means that older values in x are weighted more heavily.

            Values near 1.0 mean that the latest value has more weight. 

            NULL means that the HoltWinters function should find the optimal value of gamma.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Nullable<double> Seasonal { get; set; }
```

##### Property Value
Type:NullableDoubleThe seasonal parameter, or null of automatic.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ForecastHoltWintersFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)