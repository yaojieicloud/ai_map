# ScriptManagerExecuteScript Method (String, IDictionaryString, Object, Stream)

| ScriptManagerExecuteScript Method (String, IDictionaryString, Object, Stream) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |

Note: This API is now obsolete.
Executes the specified script.Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Obsolete (compiler warning) in 11.4Obsolete (compiler warning) in 11.3Obsolete (compiler warning) in 11.2Obsolete (compiler warning) in 11.1Obsolete (compiler warning) in 11.0Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[ScriptManager Class](T_Spotfire_Dxp_Application_Scripting_ScriptManager.md)ExecuteScript Overload[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)