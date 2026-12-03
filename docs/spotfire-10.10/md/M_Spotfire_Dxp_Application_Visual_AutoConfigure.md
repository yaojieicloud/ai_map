# VisualAutoConfigure Method

| VisualAutoConfigure Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Configures a newly created visual with reasonable default

            values given the current data set.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Visual Class](T_Spotfire_Dxp_Application_Visual.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)