# ResultValue Constructor

| ResultValue Constructor | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new result value for a result variable.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ResultValue Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_ResultValue.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)