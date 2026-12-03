# ScriptManagerExecuteScript Method (String, ScriptLanguage, IDictionaryString, Object, Stream, Boolean)

| ScriptManagerExecuteScript Method (String, ScriptLanguage, IDictionaryString, Object, Stream, Boolean) | Spotfire 15.1 API Reference |
| --- | --- |
Executes the specified script.Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ExecuteScript( string scriptCode, ScriptLanguage scriptLanguage, IDictionary<string, Object> scriptArguments, Stream outputStream, bool executeInTransaction )
```

##### Parameters
scriptCodeType:SystemStringThe IronPython script to execute.scriptLanguageType:[Spotfire.Dxp.Application.ScriptingScriptLanguage](T_Spotfire_Dxp_Application_Scripting_ScriptLanguage.md)The script language. Use one of the IronPython constants defined in[ScriptLanguage](T_Spotfire_Dxp_Application_Scripting_ScriptLanguage.md).scriptArgumentsType:System.Collections.GenericIDictionaryString,ObjectA mapping of script variable names to values, or null.

            Pass to execute the script with an empty scope.outputStreamType:System.IOStreamThe stream to which the output of the script is written, or null.

            Pass null to discard the output.executeInTransactionType:SystemBooleanIf set totruethe script is executed in a transaction on the document.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| NotSupportedException | If script support is not available in the current distribution. |

## Remarks

---
Any exceptions thrown by the script are propagated to the caller of this method.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ScriptManager Class](T_Spotfire_Dxp_Application_Scripting_ScriptManager.md)ExecuteScript Overload[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)