# FittingModelConfiguratorRegisterResultVariable Method

| FittingModelConfiguratorRegisterResultVariable Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Registers a new result variable with the fitting model.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void RegisterResultVariable( string name, string description )
```

##### Parameters
nameType:SystemStringThe name.descriptionType:SystemStringThe description.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Thrown if thenameis empty. |
| ArgumentNullException | Thrown if thenameisnull. |
| ArgumentNullException | Thrown if thedescriptionisnull. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModelConfigurator Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelConfigurator.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)