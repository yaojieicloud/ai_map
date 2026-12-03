# FittingModelOutputSetResult Method (IEnumerableString, ResultValue)

| FittingModelOutputSetResult Method (IEnumerableString, ResultValue) | Spotfire 15.1 API Reference |
| --- | --- |
Sets the result of this curve fit operation, containing the specifiedvalues, and

            with the specifiedwarningsattached to each of them.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FittingModelOutput Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelOutput.md)SetResult Overload[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)