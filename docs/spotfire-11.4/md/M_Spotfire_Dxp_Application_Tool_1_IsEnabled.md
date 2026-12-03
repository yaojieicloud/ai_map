# ToolTContextIsEnabled Method

| ToolTContextIsEnabled Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets whether or not the tool is enabled for the specified context.

            Ifcontextisnullor not of the type specified byContextType,falseis always returned.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool IsEnabled( TContext context )
```

##### Parameters
contextType:[TContext](T_Spotfire_Dxp_Application_Tool_1.md)The context.
##### Return Value
Type:Booleantrueif the specified context is enabled; otherwise,false.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ToolTContext Class](T_Spotfire_Dxp_Application_Tool_1.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)