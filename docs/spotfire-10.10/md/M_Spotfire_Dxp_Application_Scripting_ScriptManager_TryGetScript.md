# ScriptManagerTryGetScript Method

| ScriptManagerTryGetScript Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get a script with the specifiedscriptName.Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool TryGetScript( string scriptName, out ScriptDefinition script )
```

##### Parameters
scriptNameType:SystemStringThe name of the script to get.scriptType:[Spotfire.Dxp.Application.ScriptingScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)Will be assigned the script with the specified name, or null if no such script is found.
##### Return Value
Type:Booleantrueif the script is found; otherwisefalse.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ScriptManager Class](T_Spotfire_Dxp_Application_Scripting_ScriptManager.md)[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)