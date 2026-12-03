# VisualAutoConfigure Method

| VisualAutoConfigure Method | Spotfire 15.1 API Reference |
| --- | --- |
Configures a newly created visual with reasonable default

            values given the current data set.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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

            This method should only be called once.

            It implicity calls[ApplyUserPreferences](M_Spotfire_Dxp_Application_Visual_ApplyUserPreferences.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Visual Class](T_Spotfire_Dxp_Application_Visual.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)