# VisualFactoryTAutoConfigureCore Method

| VisualFactoryTAutoConfigureCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to configure data-dependent properties.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual void AutoConfigureCore( T visual )
```

##### Parameters
visualType:[T](T_Spotfire_Dxp_Application_Extension_VisualFactory_1.md)The visual.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifvisualis null. |

## Remarks

---
The default implementation does nothing except validating that the visual is not null.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VisualFactoryT Class](T_Spotfire_Dxp_Application_Extension_VisualFactory_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)