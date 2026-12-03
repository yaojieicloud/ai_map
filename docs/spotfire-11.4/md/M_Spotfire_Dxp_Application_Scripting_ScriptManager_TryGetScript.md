# ScriptManagerTryGetScript Method

| ScriptManagerTryGetScript Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get a script with the specifiedscriptName.Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ScriptManager Class](T_Spotfire_Dxp_Application_Scripting_ScriptManager.md)[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)