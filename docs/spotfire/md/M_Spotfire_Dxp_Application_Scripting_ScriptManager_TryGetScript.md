# ScriptManagerTryGetScript Method

| ScriptManagerTryGetScript Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get a script with the specifiedscriptName.Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ScriptManager Class](T_Spotfire_Dxp_Application_Scripting_ScriptManager.md)[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)