# ScriptManagerExecuteScript Method (ScriptDefinition, IDictionaryString, Object)

| ScriptManagerExecuteScript Method (ScriptDefinition, IDictionaryString, Object) | Spotfire 15.1 API Reference |
| --- | --- |
Executes the specified script.Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ExecuteScript( ScriptDefinition script, IDictionary<string, Object> scriptArguments )
```

##### Parameters
scriptType:[Spotfire.Dxp.Application.ScriptingScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)The script to execute.scriptArgumentsType:System.Collections.GenericIDictionaryString,ObjectA mapping of script parameter names to values.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | if the specified script isnull. |
| ArgumentException | if the specified scriptArguments isnull. |
| NotSupportedException | if script support is not available in the current distribution. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ScriptManager Class](T_Spotfire_Dxp_Application_Scripting_ScriptManager.md)ExecuteScript Overload[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)