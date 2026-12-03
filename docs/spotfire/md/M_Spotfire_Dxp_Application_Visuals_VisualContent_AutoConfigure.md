# VisualContentAutoConfigure Method

| VisualContentAutoConfigure Method | Spotfire 15.1 API Reference |
| --- | --- |
Configures a newly created visual with reasonable default

            values given the current data set.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void AutoConfigure()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | The node is not attached to the document. |

## Remarks

---
This method is called when a visual is created by the user, but the

            exact configuration produced is undefined and can change between versions.

            This method should only be used if you want to mimic the user's action in the application,

            and it should only be called once. 

            It implicity calls[ApplyUserPreferences](M_Spotfire_Dxp_Application_Visuals_VisualContent_ApplyUserPreferences.md).Code samples on how to create and configure a visualization are available in Spotfire Technology Network.

            Additional action needed for the Map Chart: in order to load the default layers (i.e. base map layer) you need to explicitly call[AutoConfigureLayers](M_Spotfire_Dxp_Application_Visuals_Maps_MapChart_AutoConfigureLayers.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[VisualContent Class](T_Spotfire_Dxp_Application_Visuals_VisualContent.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)