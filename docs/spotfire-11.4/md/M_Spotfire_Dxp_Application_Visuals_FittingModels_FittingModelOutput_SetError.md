# FittingModelOutputSetError Method

| FittingModelOutputSetError Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets an error that is generated for this curve fit operation.Namespace:[Spotfire.Dxp.Application.Visuals.FittingModels](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void SetError( string message )
```

##### Parameters
messageType:SystemStringThe message.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if the message isnull. |
| ArgumentException | Thrown if the message is empty. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FittingModelOutput Class](T_Spotfire_Dxp_Application_Visuals_FittingModels_FittingModelOutput.md)[Spotfire.Dxp.Application.Visuals.FittingModels Namespace](N_Spotfire_Dxp_Application_Visuals_FittingModels.md)