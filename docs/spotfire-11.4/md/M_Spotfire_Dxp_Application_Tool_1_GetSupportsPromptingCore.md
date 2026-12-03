# ToolTContextGetSupportsPromptingCore Method

| ToolTContextGetSupportsPromptingCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to return a value indicating whether this tool supports the ExecuteAndPrompt method

            which enables asynchronous prompting e.g. on the Web Player.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ToolTContext Class](T_Spotfire_Dxp_Application_Tool_1.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)