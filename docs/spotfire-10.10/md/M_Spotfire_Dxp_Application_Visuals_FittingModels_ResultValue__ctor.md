# ResultValue Constructor

| ResultValue Constructor | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new result value for a result variable.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ResultValue Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ResultValue.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)