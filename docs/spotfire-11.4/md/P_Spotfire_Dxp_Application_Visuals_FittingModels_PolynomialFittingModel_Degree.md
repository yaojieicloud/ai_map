# PolynomialFittingModelDegree Property

| PolynomialFittingModelDegree Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the degree of the polynomial.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PolynomialFittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_PolynomialFittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)