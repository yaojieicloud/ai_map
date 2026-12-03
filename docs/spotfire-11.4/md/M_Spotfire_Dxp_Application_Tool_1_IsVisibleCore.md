# ToolTContextIsVisibleCore Method

| ToolTContextIsVisibleCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets whether or not the tool should be visible in

            the application given its context. Hiding a tool will

            remove it from the user interface of its context and prevent usage.

            Override with a custom implementation to control when the tool

            is visible.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ToolTContext Class](T_Spotfire_Dxp_Application_Tool_1.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)