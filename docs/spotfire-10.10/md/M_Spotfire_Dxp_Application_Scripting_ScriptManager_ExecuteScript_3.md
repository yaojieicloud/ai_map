# ScriptManagerExecuteScript Method (String, ScriptLanguage, IDictionaryString, Object, Stream, Boolean)

| ScriptManagerExecuteScript Method (String, ScriptLanguage, IDictionaryString, Object, Stream, Boolean) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Executes the specified script.Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ScriptManager Class](T_Spotfire_Dxp_Application_Scripting_ScriptManager.md)ExecuteScript Overload[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)