# ForecastHoltWintersFittingModelSeasonal Property

| ForecastHoltWintersFittingModelSeasonal Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the seasonal (gamma) parameter of Holt-Winters specifying how to smooth the seasonal component.

            Must be within the unit interval [0, 1]. A small value means that older values in x are weighted more heavily.

            Values near 1.0 mean that the latest value has more weight.

            NULL means that the HoltWinters function should find the optimal value of gamma.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ForecastHoltWintersFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)