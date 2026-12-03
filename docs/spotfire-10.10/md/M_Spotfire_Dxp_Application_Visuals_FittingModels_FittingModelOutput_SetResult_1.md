# FittingModelOutputSetResult Method (IEnumerableString, ResultValue)

| FittingModelOutputSetResult Method (IEnumerableString, ResultValue) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the result of this curve fit operation, containing the specifiedvalues, and

            with the specifiedwarningsattached to each of them.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void SetResult( IEnumerable<string> warnings, params ResultValue[] values )
```

##### Parameters
warningsType:System.Collections.GenericIEnumerableStringThe warnings.valuesType:[Spotfire.Dxp.Application.Visuals.FittingModelsResultValue](T_Spotfire_Dxp_Application_Visuals_FittingModels_ResultValue.md)The values.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if any warning is empty. |
| ArgumentException | Thrown if the result value count differs from the result variable count. |
| ArgumentException | Thrown if any result value type differs from the corresponding result variable type. |
| ArgumentException | Thrown if any result variable is already assigned. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModelOutput Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelOutput.md)SetResult Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)