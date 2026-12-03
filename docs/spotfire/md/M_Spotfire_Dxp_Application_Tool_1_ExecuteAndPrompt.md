# ToolTContextExecuteAndPrompt Method

| ToolTContextExecuteAndPrompt Method | Spotfire 15.1 API Reference |
| --- | --- |
Executes the tool for the specified context.

            If[IsEnabled(TContext)](M_Spotfire_Dxp_Application_Tool_1_IsEnabled.md)returnsfalse, this method does nothing.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ToolTContext Class](T_Spotfire_Dxp_Application_Tool_1.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)