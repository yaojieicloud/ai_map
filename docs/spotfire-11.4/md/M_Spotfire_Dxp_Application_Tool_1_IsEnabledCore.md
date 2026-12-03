# ToolTContextIsEnabledCore Method

| ToolTContextIsEnabledCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to control when the tool is enabled.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual bool IsEnabledCore( TContext context )
```

##### Parameters
contextType:[TContext](T_Spotfire_Dxp_Application_Tool_1.md)The context of the tool. Is nevernull.
##### Return Value
Type:BooleanDefault implementation always returnstrue.
## Remarks

---
Note that this method is only called ifcontextis notnull
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ToolTContext Class](T_Spotfire_Dxp_Application_Tool_1.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)