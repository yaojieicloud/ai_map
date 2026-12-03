# ShareToolTContextExecuteCore Method (TContext, ShareToolExecutionContext)

| ShareToolTContextExecuteCore Method (TContext, ShareToolExecutionContext) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Executes the tool with the specified contextsNamespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ShareToolTContext Class](T_Spotfire_Dxp_Application_ShareTool_1.md)ExecuteCore Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)