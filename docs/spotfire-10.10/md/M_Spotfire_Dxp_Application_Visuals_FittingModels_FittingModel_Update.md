# FittingModelUpdate Method

| FittingModelUpdate Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Forces an update of this fitting model. Only allowed if[ManualUpdate](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_ManualUpdate.md)is set totrue.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void Update()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if[ManualUpdate](P_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel_ManualUpdate.md)is set tofalse. |
| [CanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_CanceledException.md) | Thrown if the update is canceled by the user. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FittingModel Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModel.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)