# ScriptManagerReplace Method

| ScriptManagerReplace Method | Spotfire 15.1 API Reference |
| --- | --- |
Replaces an existing[ScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)with another. Warning: replacing with a ScriptDefinition where the parameters are different 

            will disable any actions that execute this ScriptDefinition. 

            If the parameters are named the same and have the same types, no actions will be disabled or modified.Namespace:[Spotfire.Dxp.Application.Scripting](N_Spotfire_Dxp_Application_Scripting.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Replace( ScriptDefinition oldScriptDefinition, ScriptDefinition newScriptDefinition )
```

##### Parameters
oldScriptDefinitionType:[Spotfire.Dxp.Application.ScriptingScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)The existing (old) ScriptDefinition objectnewScriptDefinitionType:[Spotfire.Dxp.Application.ScriptingScriptDefinition](T_Spotfire_Dxp_Application_Scripting_ScriptDefinition.md)The new ScriptDefinition object
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the oldScriptDefinition object is not found in the ScriptManager |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ScriptManager Class](T_Spotfire_Dxp_Application_Scripting_ScriptManager.md)[Spotfire.Dxp.Application.Scripting Namespace](N_Spotfire_Dxp_Application_Scripting.md)