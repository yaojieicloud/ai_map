# ShareToolTContextExecuteCore Method (TContext, ShareToolExecutionContext)

| ShareToolTContextExecuteCore Method (TContext, ShareToolExecutionContext) | Spotfire 15.1 API Reference |
| --- | --- |
Executes the tool with the specified contextsNamespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected abstract IEnumerable<Object> ExecuteCore( TContext context, ShareToolExecutionContext executionContext )
```

##### Parameters
contextType:[TContext](T_Spotfire_Dxp_Application_ShareTool_1.md)The tool context.executionContextType:[Spotfire.Dxp.ApplicationShareToolExecutionContext](T_Spotfire_Dxp_Application_ShareToolExecutionContext.md)The share tool execution context.
##### Return Value
Type:IEnumerableObjectAn enumerable of prompt models that should be prompted on.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ShareToolTContext Class](T_Spotfire_Dxp_Application_ShareTool_1.md)ExecuteCore Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)