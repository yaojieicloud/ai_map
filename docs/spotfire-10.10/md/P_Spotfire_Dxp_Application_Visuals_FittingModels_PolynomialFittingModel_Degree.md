# PolynomialFittingModelDegree Property

| PolynomialFittingModelDegree Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the degree of the polynomial.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public int Degree { get; set; }
```

##### Property Value
Type:Int32The degree of the polynomial. Must be between 2 and 5.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown if the supplied value is less than 2 or greater than 5. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PolynomialFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_PolynomialFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)