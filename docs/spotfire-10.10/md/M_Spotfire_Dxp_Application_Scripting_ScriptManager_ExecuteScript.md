# ScriptManagerExecuteScript Method (ScriptDefinition, IDictionaryString, Object)

| ScriptManagerExecuteScript Method (ScriptDefinition, IDictionaryString, Object) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Executes the specified script.Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ScriptManager Class](T_Spotfire_Dxp_Application_Scripting_ScriptManager.md)ExecuteScript Overload[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)