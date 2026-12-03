# PanelAutoConfigureCore Method

| PanelAutoConfigureCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to provide custom configuration logic.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Panel Class](T_Spotfire_Dxp_Application_Panel.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)