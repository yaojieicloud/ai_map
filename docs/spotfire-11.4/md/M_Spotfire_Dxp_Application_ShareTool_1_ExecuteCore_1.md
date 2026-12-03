# ShareToolTContextExecuteCore Method (TContext, ShareToolExecutionContext)

| ShareToolTContextExecuteCore Method (TContext, ShareToolExecutionContext) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Executes the tool with the specified contextsNamespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ShareToolTContext Class](T_Spotfire_Dxp_Application_ShareTool_1.md)ExecuteCore Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)