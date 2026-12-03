# CustomVisualViewIsEditing Property

| CustomVisualViewIsEditing Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets a value indicating whether the current Spotfire UI is in editing mode. 

            Controls used to enable authoring capabilities, such as axis selectors, should only

            be visible when the Spotfire UI is in editing mode.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool IsEditing { get; }
```

##### Property Value
Type:Booleantrueif this instance is in editing mode; otherwise,false.
## Remarks

---
This property is also available directly from JavaScript using:
```csharp
window.addEventListener("SpotfireLoaded", function () { if (Spotfire.viewProperties.isEditing) { console.log("Enable authoring capabilities."); } }
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomVisualView Class](T_Spotfire_Dxp_Application_Extension_CustomVisualView.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)