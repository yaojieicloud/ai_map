# VisualFactoryGetContextSpecificDisplayNameCore Method

| VisualFactoryGetContextSpecificDisplayNameCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the display name to use when this factory appears as a switch-to target fromsourceVisual.

            Override and return a non-empty string to provide a context-specific name.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual string GetContextSpecificDisplayNameCore( VisualContent sourceVisual )
```

##### Parameters
sourceVisualType:[Spotfire.Dxp.Application.VisualsVisualContent](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)The source visual from which the user is switching.
##### Return Value
Type:StringA context-specific display name, or an empty string to use the defaultDisplayName.
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[VisualFactory Class](T_Spotfire_Dxp_Application_Extension_VisualFactory.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)