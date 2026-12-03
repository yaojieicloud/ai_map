# ForecastHoltWintersFittingModelTrend Property

| ForecastHoltWintersFittingModelTrend Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the trend (beta) parameter of Holt-Winters specifying how to smooth the trend component. Must be within the unit interval [0, 1].

            A small value means that older values in x are weighted more heavily. Values near 1.0 mean that the latest value has more weight. 

            NULL means that the HoltWinters function should find the optimal value of beta.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Nullable<double> Trend { get; set; }
```

##### Property Value
Type:NullableDoubleThe trend parameter, or null if automatic.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ForecastHoltWintersFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ForecastHoltWintersFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)