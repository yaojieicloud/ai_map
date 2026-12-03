# PanelAutoConfigureCore Method

| PanelAutoConfigureCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to provide custom configuration logic.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual void AutoConfigureCore( Panel source )
```

##### Parameters
sourceType:[Spotfire.Dxp.ApplicationPanel](T_Spotfire_Dxp_Application_Panel.md)The source. Can benull.
## Remarks

---
The default implementation copies the visible and placement

            settings from the source.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Panel Class](T_Spotfire_Dxp_Application_Panel.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)