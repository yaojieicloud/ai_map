# ScriptManagerRemove Method

| ScriptManagerRemove Method | Spotfire 15.1 API Reference |
| --- | --- |
Removes a[ScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)object from the ScriptManager. Warning - if the script is an IronPython script, and is tied to action control(s), 

            the action control(s) will need to be manually reconfigured in Spotfire.Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Remove( ScriptDefinition scriptDefinition )
```

##### Parameters
scriptDefinitionType:[Spotfire.Dxp.Application.ScriptingScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)The ScriptDefinition object. Must exist in the ScriptManager
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the supplied ScriptDefinition object is not found in the ScriptManager |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ScriptManager Class](T_Spotfire_Dxp_Application_Scripting_ScriptManager.md)[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)