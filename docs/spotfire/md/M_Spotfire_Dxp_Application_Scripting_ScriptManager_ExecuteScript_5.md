# ScriptManagerExecuteScript Method (String, IDictionaryString, Object, Stream)

| ScriptManagerExecuteScript Method (String, IDictionaryString, Object, Stream) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Executes the specified script.Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use the ExecuteScript overload that allows specifying the ScriptLanguage.")] public void ExecuteScript( string scriptCode, IDictionary<string, Object> scriptArguments, Stream outputStream )
```

##### Parameters
scriptCodeType:SystemStringThe IronPython script to execute.scriptArgumentsType:System.Collections.GenericIDictionaryString,ObjectA mapping of script variable names to values.outputStreamType:System.IOStreamThe stream to which the output of the script is written.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| NotSupportedException | if script support is not available in the current distribution. |

## Remarks

---
The script is executed in a transaction. Any exeptions thrown by the script are propagated to the caller of this method.
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[ScriptManager Class](T_Spotfire_Dxp_Application_Scripting_ScriptManager.md)ExecuteScript Overload[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)