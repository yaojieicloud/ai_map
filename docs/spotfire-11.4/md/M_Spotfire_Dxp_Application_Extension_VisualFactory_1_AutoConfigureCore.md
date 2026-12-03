# VisualFactoryTAutoConfigureCore Method

| VisualFactoryTAutoConfigureCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to configure data-dependent properties.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VisualFactoryT Class](T_Spotfire_Dxp_Application_Extension_VisualFactory_1.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)