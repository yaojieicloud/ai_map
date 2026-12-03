# FittingModelCalculateOnUntransformedValues Property

| FittingModelCalculateOnUntransformedValues Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether scale transforms should be applied before fitting or after evaluating the curve. Iftruethe fitted curves will not be affected

            by the scale transforms. This can be useful for certain fitting models where the fitting algorithm assumes untransformed data,

            or when the user wants to fit on the original data values regardless of the applied transforms.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool CalculateOnUntransformedValues { get; set; }
```

##### Property Value
Type:Boolean
## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[FittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)