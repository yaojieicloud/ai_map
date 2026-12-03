# ToolTContextIsVisibleCore Method

| ToolTContextIsVisibleCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets whether or not the tool should be visible in

            the application given its context. Hiding a tool will

            remove it from the user interface of its context and prevent usage.

            Override with a custom implementation to control when the tool

            is visible.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual bool IsVisibleCore( TContext context )
```

##### Parameters
contextType:[TContext](T_Spotfire_Dxp_Application_Tool_1.md)The context of the tool. Can benull.
##### Return Value
Type:BooleanDefault implementation always returnstrue.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ToolTContext Class](T_Spotfire_Dxp_Application_Tool_1.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)