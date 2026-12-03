# ScriptManagerExecuteScript Method (String, IDictionaryString, Object, Stream)

| ScriptManagerExecuteScript Method (String, IDictionaryString, Object, Stream) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Executes the specified script.Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[ScriptManager Class](T_Spotfire_Dxp_Application_Scripting_ScriptManager.md)ExecuteScript Overload[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)