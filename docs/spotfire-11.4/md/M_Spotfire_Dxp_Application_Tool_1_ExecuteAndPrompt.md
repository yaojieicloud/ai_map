# ToolTContextExecuteAndPrompt Method

| ToolTContextExecuteAndPrompt Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Executes the tool for the specified context.

            If[IsEnabled(TContext)](M_Spotfire_Dxp_Application_Tool_1_IsEnabled.md)returnsfalse, this method does nothing.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public IEnumerable<Object> ExecuteAndPrompt( TContext context )
```

##### Parameters
contextType:[TContext](T_Spotfire_Dxp_Application_Tool_1.md)The context.
##### Return Value
Type:IEnumerableObjectThe prompt models.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ToolTContext Class](T_Spotfire_Dxp_Application_Tool_1.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)