# ToolTContextGetSupportsPromptingCore Method

| ToolTContextGetSupportsPromptingCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to return a value indicating whether this tool supports the ExecuteAndPrompt method

            which enables asynchronous prompting e.g. on the Web Player.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected virtual bool GetSupportsPromptingCore()
```

##### Return Value
Type:Booleantrueif this tool supports prompting; otherwise,false.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ToolTContext Class](T_Spotfire_Dxp_Application_Tool_1.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)