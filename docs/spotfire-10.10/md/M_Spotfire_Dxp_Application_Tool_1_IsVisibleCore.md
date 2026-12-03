# ToolTContextIsVisibleCore Method

| ToolTContextIsVisibleCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets whether or not the tool should be visible in

            the application given its context. Hiding a tool will

            remove it from the user interface of its context and prevent usage.

            Override with a custom implementation to control when the tool

            is visible.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ToolTContext Class](T_Spotfire_Dxp_Application_Tool_1.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)