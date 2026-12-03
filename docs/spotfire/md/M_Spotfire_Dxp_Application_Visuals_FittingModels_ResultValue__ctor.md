# ResultValue Constructor

| ResultValue Constructor | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new result value for a result variable.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ResultValue( string variableName, double value )
```

##### Parameters
variableNameType:SystemStringThe name of the result variable for which the result value is.valueType:SystemDoubleThe result value.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if thevariableNameis empty. |
| ArgumentNullException | Thrown if thevariableNameisnull. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ResultValue Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ResultValue.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)